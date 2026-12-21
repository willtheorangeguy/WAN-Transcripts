"""Audition and label timestamped source segments even without diarization."""
import csv
import re
import subprocess
import sys
import winsound
from pilot import HOME, fields, manifest, json, Path

i = int(sys.argv[1])
path = Path(json.loads(manifest.read_text(encoding="utf8"))[i])
target = HOME/f"{i}.csv"
if not target.exists():
    raw = path.with_name(path.stem+"_transcript.txt").read_text(encoding="utf8")
    with target.open("x",encoding="utf-8-sig",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        for a,b,t in re.findall(r"^\[([\d.]+) --> ([\d.]+)\] *(.*)$",raw,re.M):
            writer.writerow([a,b,"?","","",t])
with target.open(encoding="utf-8-sig",newline="") as f:
    rows = list(csv.DictReader(f))
n = int(sys.argv[2]) if len(sys.argv)>2 else 0
while 0 <= n < len(rows):
    r = rows[n]
    print(n,r,flush=True)
    audio = subprocess.check_output(["ffmpeg","-loglevel","error","-ss",r["start"],"-i",str(path),
        "-t",str(float(r["end"])-float(r["start"])),"-ac","1","-ar","16000","-f","wav","pipe:1"])
    winsound.PlaySound(audio,winsound.SND_MEMORY)
    choice = input("1 Linus / 2 Luke / x exclude / r replay / b back / q quit / Enter skip > ")
    if choice=="q":
        break
    if choice=="r":
        continue
    if choice=="b":
        n=max(0,n-1)
        continue
    if choice in ("1","2","x"):
        r["host"] = {"1":"Linus","2":"Luke","x":""}[choice]
        r["topic"] = input("Topic only if starting an exchange > ") if r["host"] else ""
        tmp = target.with_suffix(".tmp")
        with tmp.open("w",encoding="utf-8-sig",newline="") as f:
            writer = csv.DictWriter(f,fields)
            writer.writeheader()
            writer.writerows(rows)
        tmp.replace(target)
    n+=1
