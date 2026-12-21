import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home() / "WAN-Local"
HOME.mkdir(exist_ok=True)
DB = HOME / "archive.db"


def index():
    with sqlite3.connect(DB) as db:
        db.execute("DROP TABLE IF EXISTS clips")
        db.execute("CREATE VIRTUAL TABLE clips USING fts5(episode UNINDEXED,seconds UNINDEXED,words)")
        for p in sorted(ROOT.glob("20*/*_transcript.txt")):
            episode = p.stem.removesuffix("_transcript")
            lines = re.findall(r"^\[([\d.]+) --> [\d.]+\]\s*(.+)$", p.read_text(encoding="utf-8"), re.M)
            for i in range(0, len(lines), 18):
                db.execute("INSERT INTO clips VALUES(?,?,?)",
                           (episode, int(float(lines[i][0])), " ".join(t for _, t in lines[i:i+18])))
        print(db.execute("SELECT count(distinct episode),count(*) FROM clips").fetchone())


def search(topic):
    terms = [w for w in re.findall(r"\w+", topic.lower())
             if w not in "the a an if what how should would could about and or for from with does it to is are in of".split()]
    if not terms or not DB.exists():
        return []
    terms=list(dict.fromkeys(terms))[:16]
    with sqlite3.connect(DB) as db:
        hits=db.execute("SELECT * FROM clips WHERE clips MATCH ? ORDER BY rank LIMIT 180",
                        (" OR ".join(f'"{w}"' for w in terms),)).fetchall()
    def relevance(row):
        title,_,words=row
        body=set(re.findall(r"\w+",words.lower()))
        return sum((t in body)+1.5*(len(t)>3 and t in title.lower()) for t in terms)
    selected={}
    for row in sorted(hits,key=relevance,reverse=True):
        selected.setdefault(row[0],row)
        if len(selected)==3:
            break
    return list(selected.values())


if __name__ == "__main__":
    index()
