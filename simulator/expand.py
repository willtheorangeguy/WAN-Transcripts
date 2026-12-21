"""Select and label dialogue windows across the archive. Cache each episode independently."""
import json
import hashlib
import re
import sys
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import numpy as np
from cluster import HOME, sherpa_onnx, embed
from archive import ROOT

CACHE = HOME/"expanded"
CACHE.mkdir(exist_ok=True)
state = threading.local()
BAD = re.compile(r"sponsor|lttstore|promo code|merch message|our partner|discount|dbrand|secretlab|link below|thanks to|use code|squarespace|floatplane\\.com|linus tech tips store",re.I)
LINE = re.compile(r"^\[([\d.]+) --> ([\d.]+)\] *(.*)$",re.M)


def other(x):
    if not hasattr(state,"model"):
        state.model = sherpa_onnx.SpeakerEmbeddingExtractor(
            sherpa_onnx.SpeakerEmbeddingExtractorConfig(model=str(HOME/"verify.onnx"),num_threads=1))
    s = state.model.create_stream()
    s.accept_waveform(16000,x)
    s.input_finished()
    v = np.asarray(state.model.compute(s))
    return v/np.linalg.norm(v)


def audio(p,start,dur):
    return np.frombuffer(subprocess.check_output(["ffmpeg","-loglevel","error","-ss",str(start),
        "-i",str(p),"-t",str(dur),"-ac","1","-ar","16000","-f","f32le","pipe:1"],timeout=60),dtype="<f4")


def references():
    rows=[json.loads(x) for x in (HOME/"automatic/filtered/checked/train.jsonl").read_text().splitlines()]
    samples=[]
    for p in json.loads((HOME/"pilot.json").read_text())[2:]:
        turns=[t for r in rows if r["episode"]==p.split("\\")[-1][:-4] for t in r["turns"]]
        for name in ("Linus","Luke"):
            for t in sorted((t for t in turns if t["host"]==name),key=lambda t:abs(t["end"]-t["start"]-4))[:4]:
                samples.append((name,p,t))
    def process(args):
        n,p,t=args
        x=audio(p,t["start"],min(5,t["end"]-t["start"]))
        return n,embed(x),other(x)
    with ThreadPoolExecutor(6) as pool:
        vectors=list(pool.map(process,samples))
    matrix=[]
    for k in (1,2):
        for name in ("Linus","Luke"):
            v=np.stack([r[k] for r in vectors if r[0]==name])
            mean=v.mean(0)
            v=v[v@mean>0.5*(mean@mean)]
            matrix.append(v.mean(0)/np.linalg.norm(v.mean(0)))
    np.savez(CACHE/"voices.npz",*matrix)
    return matrix


def classify(x):
    if len(x)<16000*.85:
        return None
    s=np.array(refs[:2])@embed(x)
    if s.max()<(.48 if solo else .36) or abs(s[0]-s[1])<(.22 if solo else .14):
        return None
    v=np.array(refs[2:])@other(x)
    if v.argmax()!=s.argmax() or v.max()<(.40 if solo else .32) or abs(v[0]-v[1])<(.18 if solo else .10):
        return None
    return ("Linus","Luke")[s.argmax()]


def collect(mp3,lines):
    start=lines[0][0]
    signal=audio(mp3,start,lines[-1][1]-start+.15)
    groups=[]
    turns=[]
    for a,b,text in lines:
        duration=b-a
        if not solo and duration<.85 and len(text.split())<=3:
            continue
        ids=[]
        if .85<=duration<=13 and not BAD.search(text):
            boundaries=np.linspace(int((a-start)*16000),int((b-start)*16000),max(1,int(duration/2.1))+1,dtype=int)
            for x,y in zip(boundaries,boundaries[1:]):
                ids.append(classify(signal[x:y]))
                if not ids[-1] or ids[-1]!=ids[0]:
                    break
        name=ids[0] if ids and ids[0] and len(set(ids))==1 else None
        if turns and (not name or a-turns[-1]["end"]>1.65 or b-turns[0]["start"]>95):
            groups.append(turns)
            turns=[]
        if not name:
            continue
        if turns and name==turns[-1]["host"]:
            turns[-1]["text"]+=" "+text
            turns[-1]["end"]=b
        else:
            turns.append(dict(host=name,text=text,start=a,end=b))
    if solo:
        return [[t] for g in groups+[turns] for t in g
                if 30<=len(t["text"].split())<=95 and t["end"]-t["start"]>=10]
    return [g for g in groups+[turns] if len(g)>=2 and sum(len(t["text"].split()) for t in g)>=30]


def process(item):
    idx,p=item
    key=p.stem[:-11]
    target=CACHE/(hashlib.sha256(key.encode()).hexdigest()[:20]+".json")
    accepted=HOME/"accepted"/target.name
    if solo:
        if not accepted.exists() or json.loads(accepted.read_text()):
            return
        target=HOME/"solo"/target.name
        prior=HOME/"solo-accepted"/target.name
        if retry and prior.exists() and json.loads(prior.read_text()):
            return
    if retry and (not accepted.exists() or json.loads(accepted.read_text())):
        return
    if not retry and target.exists():
        return
    try:
        mp3=p.with_name(key+".mp3")
        if not mp3.exists():
            mp3=next(q for q in p.parent.glob("*.mp3") if q.stem.startswith(key))
        lines=[(float(a),float(b),t.strip()) for a,b,t in LINE.findall(p.read_text(encoding="utf8"))]
        options=[]
        for j in range(0,len(lines),10):
            a=lines[j][0]
            if a<200 or a>lines[-1][1]-150:
                continue
            sub=[r for r in lines[j:j+100] if r[1]<=a+100]
            if not sub or any(BAD.search(r[2]) for r in sub):
                continue
            score=sum(1 for x,y,t in sub if 1.3<y-x<5)+sum("?" in r[2] for r in sub)*2
            if solo:
                score=sum(y-x for x,y,t in sub if 2.1<y-x<9)
            options.append((score,a,sub))
        groups=[]
        tried=json.loads(target.read_text())["windows"] if retry and target.exists() else []
        limit=len(tried)+(4 if retry else 2)
        for _,a,sub in sorted(options,reverse=True):
            if any(abs(a-b)<110 for b in tried):
                continue
            tried.append(a)
            groups.extend(collect(mp3,sub))
            if (solo and groups) or any(len(g)>=4 for g in groups) or len(tried)>=limit or (retry and len(groups)>=2):
                break
        record=dict(episode=key,year=p.parent.name,windows=tried,groups=groups)
        target.with_suffix(".tmp").write_text(json.dumps(record))
        target.with_suffix(".tmp").replace(target)
        print(idx,p.parent.name,len(tried),len(groups),max(map(len,groups),default=0),flush=True)
    except Exception as exc:
        print(idx,p,repr(exc),file=sys.stderr,flush=True)


retry="--retry" in sys.argv
solo="--solo" in sys.argv
def init():
    global refs
    refs=list(np.load(CACHE/"voices.npz").values())


if __name__=="__main__":
    (HOME/"solo").mkdir(exist_ok=True)
    saved=CACHE/"voices.npz"
    refs=list(np.load(saved).values()) if saved.exists() else references()
    assert refs[0]@refs[1]<.75 and refs[2]@refs[3]<.75
    pilot={p.split("\\")[-1][:-4] for p in json.loads((HOME/"pilot.json").read_text())}
    files=[p for p in sorted(ROOT.glob("20*/*_transcript.txt"),reverse=True) if p.stem[:-11] not in pilot]
    bounds=[int(a) for a in sys.argv[1:] if a.isdigit()]
    first=bounds[0] if bounds else 0
    last=bounds[1] if len(bounds)>1 else len(files)
    with ProcessPoolExecutor(5 if retry else 6,initializer=init) as pool:
        list(pool.map(process,enumerate(files[first:last],first)))
