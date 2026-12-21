import csv
import json
import sys
from pathlib import Path

from archive import HOME, ROOT

manifest = HOME / "pilot.json"
fields = "start end cluster host topic text".split()


def select():
    if manifest.exists():
        return
    files = sorted((ROOT/"2026").glob("*_transcript.txt"))
    episodes = [str(files[i].with_name(files[i].name[:-15]+".mp3")) for i in range(0,50,5)]
    assert all(Path(x).exists() for x in episodes)
    manifest.write_text(json.dumps(episodes,indent=2),encoding="utf8")


def separate(i, path):
    import whisperx
    from whisperx.diarize import DiarizationPipeline
    from huggingface_hub import get_token
    import torch
    import gc
    import re

    audio = whisperx.load_audio(path)
    source = Path(path).with_name(Path(path).stem+"_transcript.txt")
    lines = re.findall(r"^\[([\d.]+) --> ([\d.]+)\] *(.*)$",source.read_text(encoding="utf8"),re.M)
    segments = [dict(start=float(a),end=float(b),text=t) for a,b,t in lines]
    diarizer = DiarizationPipeline(model_name="pyannote/speaker-diarization-community-1",
                                  token=get_token(),device="cuda")
    diar = diarizer(audio)
    del diarizer
    gc.collect()
    torch.cuda.empty_cache()
    aligner, meta = whisperx.load_align_model(language_code="en",device="cuda")
    aligned = whisperx.align(segments,aligner,meta,audio,"cuda")
    rows = []
    segments = whisperx.assign_word_speakers(diar,aligned)["segments"]
    for word in (w for segment in segments for w in segment.get("words", [])):
        if "start" not in word or "end" not in word:
            continue
        a,b = word["start"],word["end"]
        speaker = word.get("speaker","?")
        if rows and speaker == rows[-1][2] and a-rows[-1][1]<1.5 and b-rows[-1][0]<25:
            rows[-1][1] = b
            rows[-1][-1] += " "+word["word"]
        else:
            rows.append([a,b,speaker,"","",word["word"]])
    with (HOME/f"{i}.csv").open("x",newline="",encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        writer.writerows(rows)


def conversations(rows, episode):
    block = []
    for row in [*rows,None]:
        valid = row and row["host"] in ("Linus","Luke") and row["text"].strip()
        if block and (not valid or row["topic"].strip() or len(block)>=12 or
                      float(row["start"])-float(block[-1]["end"])>5):
            if len(set(r["host"] for r in block))==2:
                yield dict(episode=episode,start=block[0]["start"],end=block[-1]["end"],
                           topic=block[0]["topic"],dialogue="\n".join(r["host"]+": "+r["text"] for r in block))
            block = []
        if valid and (block or row["topic"].strip()):
            block.append(row)


def export(paths):
    data = []
    for i,path in enumerate(paths):
        with (HOME/f"{i}.csv").open(encoding="utf-8-sig",newline="") as f:
            examples = list(conversations(csv.DictReader(f),Path(path).stem))
        if not examples:
            raise ValueError(f"No reviewed dialogue in {i}.csv")
        data.append(examples)
    for split, groups in [("train",data[2:]),("eval",data[:2])]:
        (HOME/f"{split}.jsonl").write_text("".join(json.dumps(x)+"\n" for g in groups for x in g))
    (HOME/"examples.txt").write_text("\n\n".join(g[0]["dialogue"] for g in data[2:5]),encoding="utf8")


if __name__ == "__main__":
    select()
    paths = json.loads(manifest.read_text(encoding="utf8"))
    if len(set(paths)) != len(paths):
        raise ValueError("Duplicate episode")
    if sys.argv[1:] == ["export"]:
        export(paths)
    elif sys.argv[1:]:
        i = int(sys.argv[1])
        separate(i,paths[i])
    else:
        print(*enumerate(paths),sep="\n")
