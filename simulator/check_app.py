"""Check the deployed adapter, turn layout, repetition and direct training overlap."""
import json
import re
import sys
import urllib.request
from app import HOME, AVAILABLE, LOCAL, generate
from compare import topics


def grams(s,n):
    w=re.findall(r"\w+",re.sub(r"(?:Linus|Luke):","",s).lower())
    return list(zip(*(w[j:] for j in range(n))))


training=set()
for line in (HOME/"runs/archive/train.jsonl").read_text().splitlines():
    training.update(grams(json.loads(line)["dialogue"],15))

for key in sys.argv[1:]:
    model=next(m for m,v in AVAILABLE.items() if v==key)
    target=HOME/"bench"/("brief-"+key+".jsonl")
    count=len(target.read_text().splitlines()) if target.exists() else 0
    for i,topic in enumerate(topics):
        if i<count:
            continue
        result=list(generate(topic,"",6,.65,False,model))[-1]
        with urllib.request.urlopen(LOCAL+"/lora-adapters") as res:
            applied=[x["path"] for x in json.load(res) if x["scale"]>0]
        assert len(applied)==1 and applied[0].endswith("\\"+key+".gguf")
        hosts=re.findall(r"(?m)^(Linus|Luke):",result)
        phrases=grams(result,8)
        row=dict(topic=topic,text=result,correct=hosts==["Linus","Luke"]*3,
                 repeated=len(set(phrases))<len(phrases),
                 overlap=bool(set(grams(result,15))&training))
        with target.open("a") as f:
            print(json.dumps(row),file=f)
    results=[json.loads(x) for x in target.read_text().splitlines()]
    print(key,len(results),{k:sum(r[k] for r in results) for k in ["correct","repeated","overlap"]})
