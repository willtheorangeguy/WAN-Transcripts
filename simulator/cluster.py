"""Local speaker clustering using the public English CAM++ ONNX model."""
import csv
import json
import re
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from archive import HOME

sys.path.insert(0, str(HOME/"deps"))
import sherpa_onnx

local = threading.local()


def embed(samples):
    if not hasattr(local, "model"):
        config = sherpa_onnx.SpeakerEmbeddingExtractorConfig(
            model=str(HOME/"speaker.onnx"), num_threads=1)
        local.model = sherpa_onnx.SpeakerEmbeddingExtractor(config)
    stream = local.model.create_stream()
    stream.accept_waveform(16000, samples)
    stream.input_finished()
    vec = np.array(local.model.compute(stream))
    return vec / max(1e-9, np.linalg.norm(vec))


def extract(i, limit):
    source = Path(json.loads((HOME/"pilot.json").read_text())[i])
    text = source.with_name(source.stem+"_transcript.txt").read_text(encoding="utf8")
    rows = [(float(a),float(b),t) for a,b,t in re.findall(
        r"^\[([\d.]+) --> ([\d.]+)\] *(.*)$",text,re.M) if float(b)<=limit]
    audio = np.frombuffer(subprocess.check_output(["ffmpeg","-loglevel","error","-i",str(source),
        "-t",str(limit),"-ac","1","-ar","16000","-f","f32le","pipe:1"]),dtype="<f4")
    spans = []
    for j,(a,b,t) in enumerate(rows):
        if b-a<1.3:
            continue
        points = np.linspace(a,b,1+max(1,int((b-a)/2.3)))
        spans.extend((j,int(x*16000),int(y*16000)) for x,y in zip(points,points[1:]))
    with ThreadPoolExecutor(6) as pool:
        vectors = list(pool.map(embed,(audio[a:b] for _,a,b in spans)))
    np.savez(HOME/f"voices-{i}.npz",vectors=vectors,spans=spans,rows=rows)
    print(i,len(rows),len(vectors),flush=True)


if __name__=="__main__":
    for i in sys.argv[2:]:
        extract(int(i),int(sys.argv[1]))
