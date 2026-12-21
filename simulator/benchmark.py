"""Reproducible generation tests against identical local GGUF weights."""
import json
import re
import subprocess
import sys
import time
import urllib.request
from app import HOME, STYLE, FORMAT
from compare import topics

url="http://127.0.0.1:8087"
folder=HOME/"bench"
folder.mkdir(exist_ok=True)
base=next(s[5:] for s in subprocess.check_output(
    ["ollama","show","qwen2.5:7b","--modelfile"],text=True).splitlines() if s.startswith("FROM "))


def test(v):
    target=folder/(v+".jsonl")
    saved=target.read_text().splitlines() if target.exists() else []
    cmd=[str(HOME/"runtime"/"llama-server.exe"),"-m",base,"--host","127.0.0.1",
         "--port","8087","--alias",v,"-ngl","99","-np","1","-c","4096"]
    if v!="base":
        cmd.extend(["--lora",str(HOME/(v+".gguf"))])
    with (folder/(v+".log")).open("w") as log:
        proc=subprocess.Popen(cmd,stdout=log,stderr=log,creationflags=subprocess.CREATE_NO_WINDOW)
    try:
        for _ in range(90):
            if proc.poll() is not None:
                raise RuntimeError("server failed")
            try:
                with urllib.request.urlopen(url+"/v1/models",timeout=2) as r:
                    if json.load(r)["data"][0]["id"]==v:
                        break
            except OSError:
                pass
            time.sleep(1)
        else:
            raise TimeoutError()
        for i,topic in enumerate(topics):
            if i<len(saved):
                continue
            body=dict(model=v,max_tokens=450,seed=731+i,temperature=.65,repeat_penalty=1.08,
                messages=[dict(role="system",content=STYLE+FORMAT),
                          dict(role="user",content=f"Topic: {topic}\nWrite exactly six concise turns. Stop after turn six.")])
            req=urllib.request.Request(url+"/v1/chat/completions",json.dumps(body).encode(),
                                       {"Content-Type":"application/json"})
            with urllib.request.urlopen(req,timeout=180) as r:
                text=json.load(r)["choices"][0]["message"]["content"]
            hosts=re.findall(r"(?i)\b(Linus|Luke)\**:",text)
            words=text.lower().split()
            phrases=list(zip(*(words[j:] for j in range(8))))
            row=dict(topic=topic,text=text,alternating=len(hosts)>=6 and all(
                a!=b for a,b in zip(hosts[:5],hosts[1:6])),exact=len(hosts)==6,
                repeated=len(set(phrases))<len(phrases))
            with target.open("a") as f:
                print(json.dumps(row),file=f)
        rows=[json.loads(x) for x in target.read_text().splitlines()]
        print(v,{k:sum(r[k] for r in rows) for k in ["alternating","exact","repeated"]},flush=True)
    finally:
        proc.terminate()
        proc.wait(timeout=20)


for version in sys.argv[1:]:
    test(version)
