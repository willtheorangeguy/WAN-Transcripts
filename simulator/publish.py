"""Save only the trained adapter and inference weights. Verify a private Hub copy."""
import hashlib
import json
import shutil
import subprocess
import sys
from huggingface_hub import HfApi
from archive import HOME

version,run,number,episodes = sys.argv[1:]
dest = HOME/"models"/version
dest.mkdir(parents=True,exist_ok=True)
source = str(dest).replace("\\","/").replace("C:","/mnt/c")
for name in ["adapter_config.json","adapter_model.safetensors"]:
    subprocess.run(["wsl","-d","Ubuntu","--cd","~","--","cp",run+"/adapter/"+name,source+"/"],check=True)
shutil.copyfile(HOME/(version+".gguf"),dest/"adapter.gguf")
(dest/"README.md").write_text(f"""---
base_model: unsloth/Qwen2.5-7B-Instruct-bnb-4bit
library_name: peft
tags:
- lora
- qwen2
- text-generation
language:
- en
---
# WAN After Hours · {version}

Private experimental QLoRA adapter for fictional two-host tech discussions. Unofficial, unaffiliated with the hosts. Generated statements are fictional and may be inaccurate or reproduce fragments of recorded dialogue. Do not attribute them to the hosts.

Trained for one epoch on {number} automatically labeled examples sampled from {episodes} episodes. {"Includes single-host examples when no reliable two-host exchange was available." if version=="archive" else "Examples are two-host exchanges."} Audio windows and labels are imperfect. The training data is not included. Review rights and memorization risks before sharing. This is an adapter, not a standalone model.

Use the base tokenizer with the PEFT adapter in this directory. Alternatively load adapter.gguf with llama.cpp alongside Qwen2.5-7B-Instruct GGUF using --lora. The GGUF is an alternative encoding of the adapter, not an additional layer.
""",encoding="utf8")
files = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in dest.iterdir()
         if p.name in ["README.md","adapter_model.safetensors","adapter_config.json","adapter.gguf"]}
(dest/"checksums.json").write_text(json.dumps(files,indent=2))
api = HfApi()
repo = "willtheorangeguy/wan-after-hours-qwen2.5-7b-"+version
if api.whoami()["name"]!="willtheorangeguy":
    raise RuntimeError("Unexpected account")
if version!="pilot":
    api.create_repo(repo,private=True,exist_ok=True)
info = api.model_info(repo)
if not info.private or any(s.rfilename!=".gitattributes" for s in info.siblings):
    raise RuntimeError("Expected an empty private repo")
api.upload_folder(repo_id=repo,folder_path=dest,allow_patterns=[*files,"checksums.json"],parent_commit=info.sha)
info = api.model_info(repo,files_metadata=True)
remote = {s.rfilename:s for s in info.siblings}
assert info.private and set(files)<=remote.keys()
for name in ["adapter_model.safetensors","adapter.gguf"]:
    assert remote[name].lfs.sha256==files[name]
print(repo,info.sha,"private and verified")
