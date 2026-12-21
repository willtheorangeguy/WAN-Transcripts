"""Independent embedding cross-check for the automatic pilot, not a human audit."""
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import cluster
from cluster import HOME, sherpa_onnx, local

episodes = json.loads((HOME/"pilot.json").read_text())
root = HOME/"automatic"/"filtered"
dest = root/"checked"
dest.mkdir(exist_ok=True)


def embed(x):
    if not hasattr(local,"model"):
        local.model = sherpa_onnx.SpeakerEmbeddingExtractor(
            sherpa_onnx.SpeakerEmbeddingExtractorConfig(model=str(HOME/"verify.onnx"),num_threads=1))
    return cluster.embed(x)


def audio(i):
    return np.frombuffer(subprocess.check_output(["ffmpeg","-loglevel","error","-i",episodes[i],
        "-t","3600","-ac","1","-ar","16000","-f","f32le","pipe:1"]),dtype="<f4")


def windows(sound,a,b):
    n = max(1,int((b-a)/2))
    points = np.linspace(int(a*16000),int(b*16000),n+1,dtype=int)
    return [sound[x:y] for x,y in zip(points,points[1:])]


# The two adjacent speakers in the original intro explicitly address Luke and reply.
sample = audio(3)
refs = np.stack([embed(sample[int(a*16000):int(b*16000)]) for a,b in [(2.48,4.26),(4.44,6.2)]])
for split in ("train","eval"):
    rows = [json.loads(x) for x in (root/f"{split}.jsonl").read_text().splitlines()]
    current = None
    counts = [0,0]
    with ThreadPoolExecutor(6) as pool, (dest/f"{split}.jsonl").open("w") as f:
        for row in rows:
            if current != row["episode"]:
                current = row["episode"]
                sound = audio(next(i for i,p in enumerate(episodes) if p.endswith(current+".mp3")))
            keep = True
            for turn in row["turns"]:
                parts = windows(sound,turn["start"],turn["end"])
                scores = np.stack(list(pool.map(embed,parts)))@refs.T
                host = int(turn["host"]=="Luke")
                margin = scores[:,host]-scores[:,1-host]
                counts[1]+=1
                counts[0]+=int(margin.mean()>0)
                if margin.min()<0 or margin.mean()<.06:
                    keep = False
            if keep:
                print(json.dumps(row),file=f)
    print(split,"mean vote agreement",counts,"kept",len((dest/f"{split}.jsonl").read_text().splitlines()),flush=True)
