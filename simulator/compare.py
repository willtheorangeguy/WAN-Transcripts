import sys
import time
from app import HOME, generate, models

topics = """Subscription Windows
Steam Deck OLED repairability
Should games require kernel anti-cheat?
A GPU with upgradeable VRAM
AI replacing search engines
The last physical game store
Banning targeted ads
Linux on every school computer
Right to repair for tractors
An open source phone
What if SSDs doubled in price?
Home NAS versus cloud
A 1000 Hz monitor
Should reviewers accept prototypes?
Free internet funded by ads
A laptop without ports
Why do smart TVs need accounts?
A console built around mods
Should gamers buy used GPUs?
One universal charger""".splitlines()

if __name__ == "__main__":
    model = sys.argv[1] if len(sys.argv)>1 else models()[0]
    assert model in models()
    folder = HOME / model.replace(":","_").replace("/","_")
    folder.mkdir(exist_ok=True)
    for i,topic in enumerate(topics):
        for style in (False,True):
            path = folder / f"{i}-{style}.md"
            if path.exists():
                continue
            start = time.monotonic()
            output = list(generate(topic,"",6,.7,False,model,style))[-1]
            path.write_text("Fictional simulation\n"+output,encoding="utf8")
            print(path.name,round(time.monotonic()-start,2),flush=True)
