"""Conservative automatic labels for the original ten-episode pilot."""
import json
import re
from pathlib import Path
import numpy as np
from sklearn.cluster import KMeans
from archive import HOME

episodes = json.loads((HOME/"pilot.json").read_text())
data = [np.load(HOME/f"voices-{i}.npz") for i in range(10)]
# Fit only to the first 20 minutes of the training episodes.
X = np.vstack([d["vectors"][d["spans"][:,2]<=1200*16000] for d in data[2:]])
km = KMeans(4,n_init=5,random_state=0).fit(X)
C = km.cluster_centers_
C /= np.linalg.norm(C,axis=1)[:,None]
anchor = data[3]
assert "Luke, you're so out of practice" in anchor["rows"][1,2]
linus,luke = (anchor["vectors"][1:3]@C.T).argmax(axis=1)
assert linus != luke
A = C[C@C[linus]>.8]
B = C[C@C[luke]>.8]
assert len(A)==2 and len(B)==1
out = HOME/"automatic"
out.mkdir(exist_ok=True)


def examples(i,d):
    v = d["vectors"]
    scores = np.stack([(v@A.T).max(1),(v@B.T).max(1)],axis=1)
    labels = scores.argmax(axis=1)
    good = (scores.max(axis=1)>.45)&(abs(scores[:,0]-scores[:,1])>.2)
    groups = []
    turns = []
    for j,(a,b,text) in enumerate(d["rows"]):
        ix = d["spans"][:,0]==j
        a,b = float(a),float(b)
        if not ix.any() and b-a<1.3:
            continue
        valid = (ix.any() and good[ix].all() and len(set(labels[ix]))==1
                 and not re.search(r"sponsor|lttstore|promo code|merch message|partner|discount|dbrand|secretlab|link below|thanks to",text,re.I))
        if turns and (not valid or a-turns[-1]["end"]>1.35 or b-turns[0]["start"]>90):
            groups.append(turns)
            turns = []
        if not valid:
            continue
        host = ["Linus","Luke"][labels[ix][0]]
        if turns and turns[-1]["host"]==host:
            turns[-1]["text"]+=" "+text
            turns[-1]["end"]=b
        else:
            turns.append(dict(host=host,text=text,start=a,end=b))
    for block in groups+[turns]:
        if len(block)<2 or min(len(t["text"].split()) for t in block)<3:
            continue
        dialogue = "\n".join(t["host"]+": "+t["text"] for t in block)
        if len(dialogue.split())<25:
            continue
        yield dict(episode=Path(episodes[i]).stem,start=block[0]["start"],end=block[-1]["end"],
                   topic=Path(episodes[i]).stem.split(" - WAN Show")[0],dialogue=dialogue,turns=block)


for split,ids in [("train",range(2,10)),("eval",range(2))]:
    rows = [r for i in ids for r in examples(i,data[i])]
    print(split,len(rows),sum(len(r["turns"]) for r in rows))
    (out/f"{split}.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rows))
