"""Small ablation using the same archive adapter at reduced scale."""
import json
import urllib.request
import subprocess
import time
from app import HOME, STYLE, FORMAT
from compare import topics
from dialogue import grammar

url="http://127.0.0.1:8087"
base=next(s[5:] for s in subprocess.check_output(["ollama","show","qwen2.5:7b","--modelfile"],text=True).splitlines() if s.startswith("FROM "))
cmd=[str(HOME/"runtime"/"llama-server.exe"),"-m",base,"--host","127.0.0.1",
     "--port","8087","--alias","tune","-ngl","99","-np","1","-c","4096","--lora",str(HOME/"archive.gguf")]
with (HOME/"bench/tune.log").open("w") as f:
    proc=subprocess.Popen(cmd,stdout=f,stderr=f,creationflags=subprocess.CREATE_NO_WINDOW)
try:
    for _ in range(60):
        if proc.poll() is not None:
            raise RuntimeError("Startup failed")
        try:
            if json.load(urllib.request.urlopen(url+"/v1/models"))["data"][0]["id"]=="tune":
                break
        except OSError:
            time.sleep(1)
    else:
        raise TimeoutError()
    for scale in [.55,1]:
        req=urllib.request.Request(url+"/lora-adapters",json.dumps([dict(id=0,scale=scale)]).encode(),{"Content-Type":"application/json"})
        urllib.request.urlopen(req).read()
        for i,topic in enumerate(topics[:4]):
            body=dict(model="tune",max_tokens=850,temperature=.65,repeat_penalty=1.12,seed=42+i,
                      grammar=grammar(6),messages=[dict(role="system",content=STYLE+FORMAT),
                      dict(role="user",content=f"Topic: {topic}\nWrite exactly six concise turns. Stop after turn six. Open with a specific question about this topic. Keep each turn under 30 words. Focus on one real tradeoff. No invented product claims. Treat hypothetical changes as hypothetical.")])
            req=urllib.request.Request(url+"/v1/chat/completions",json.dumps(body).encode(),{"Content-Type":"application/json"})
            text=json.load(urllib.request.urlopen(req,timeout=120))["choices"][0]["message"]["content"]
            print(json.dumps(dict(scale=scale,topic=topic,text=text)),flush=True)
finally:
    proc.terminate()
