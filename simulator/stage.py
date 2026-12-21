"""Build a frozen dataset with the same two held-out episodes as the pilot."""
import hashlib
import json
import sys
from collections import Counter
from archive import HOME

label=sys.argv[1]
base=HOME/"automatic"/"filtered"/"checked"
dest=HOME/"runs"/label
new=[r for f in sorted((HOME/"accepted").glob("*.json")) for r in json.loads(f.read_text())]
if "--solo" in sys.argv:
    used={r["episode"] for r in new}
    new.extend(r for f in sorted((HOME/"solo-accepted").glob("*.json"))
               for r in json.loads(f.read_text()) if r["episode"] not in used)
new.sort(key=lambda r:(-len(r["turns"]),r["episode"]))
if len(sys.argv)>2 and sys.argv[2].isdigit():
    new=new[:int(sys.argv[2])]
train=[json.loads(s) for s in (base/"train.jsonl").read_text().splitlines()]+new
test=[json.loads(s) for s in (base/"eval.jsonl").read_text().splitlines()]
episodes={r["episode"] for r in train}
assert not episodes.intersection(x["episode"] for x in test)
seen=set()
clean=[]
for row in train:
    key=" ".join(row["dialogue"].lower().split())
    if key in seen or any(key in " ".join(x["dialogue"].lower().split()) for x in test):
        continue
    seen.add(key)
    clean.append(row)
episodes={r["episode"] for r in clean}
stats=dict(examples=len(clean),episodes=len(episodes),years=Counter(r.get("year","pilot") for r in clean),
           lengths=Counter(len(r["turns"]) for r in clean))
dest.mkdir(parents=True,exist_ok=False)
(dest/"train.jsonl").write_bytes("".join(json.dumps(r)+"\n" for r in clean).encode())
(dest/"eval.jsonl").write_bytes((base/"eval.jsonl").read_bytes())
stats["run"]="wan-"+hashlib.sha256((dest/"train.jsonl").read_bytes()+b"\0"+(dest/"eval.jsonl").read_bytes()).hexdigest()[:12]
(dest/"stats.json").write_text(json.dumps(stats,indent=2))
print(stats)
