import hashlib
import json
import sys
from pathlib import Path

from unsloth import FastLanguageModel, is_bfloat16_supported
from datasets import Dataset
from trl import SFTConfig, SFTTrainer

root = Path(sys.argv[1])
raw = [(root/f"{name}.jsonl").read_bytes() for name in ("train","eval")]
train, test = [[json.loads(line) for line in blob.splitlines()] for blob in raw]
assert {x["episode"] for x in train}.isdisjoint(x["episode"] for x in test)
out = Path.home() / ("wan-"+hashlib.sha256(b"\0".join(raw)).hexdigest()[:12])
out.mkdir(exist_ok=False)
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="unsloth/Qwen2.5-7B-Instruct-bnb-4bit",max_seq_length=2048,load_in_4bit=True)
model = FastLanguageModel.get_peft_model(model,r=16,lora_alpha=16,
    target_modules=["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"],
    use_gradient_checkpointing="unsloth",random_state=42)


def dataset(rows):
    examples = []
    for index,x in enumerate(rows):
        request="Topic: "+x["topic"]
        if len(x["turns"])==1:
            request+="\nWrite one short reply as "+x["turns"][0]["host"]+"."
        elif rows is train and "--turns" in sys.argv and index%4:
            count=len(x["turns"])
            length=["zero","one","two","three","four","five","six","seven","eight","nine","ten"]
            amount=length[count] if count<len(length) and index%2 else str(count)
            request+=f"\nWrite exactly {amount} concise turns. Stop after turn {amount}."
        messages = [{"role":"system","content":"Write fictional WAN Show dialogue with alternating Linus: and Luke: lines."},
                    {"role":"user","content":request},
                    {"role":"assistant","content":x["dialogue"]}]
        if len(tokenizer.apply_chat_template(messages,tokenize=True,return_dict=False)) <= 2048:
            examples.append(dict(prompt=messages[:-1],completion=messages[-1:]))
    if not examples:
        raise ValueError("No examples fit the context window")
    return Dataset.from_list(examples)


bf = is_bfloat16_supported()
trainer = SFTTrainer(model=model,processing_class=tokenizer,train_dataset=dataset(train),
    eval_dataset=dataset(test),args=SFTConfig(output_dir=str(out),max_length=2048,
    per_device_train_batch_size=1,per_device_eval_batch_size=1,gradient_accumulation_steps=8,
    num_train_epochs=1,learning_rate=5e-5 if "--turns" in sys.argv else 1e-4,bf16=bf,fp16=not bf,optim="adamw_8bit",
    completion_only_loss=True,save_strategy="epoch",logging_steps=1,report_to="none",seed=42))
(out/"config.json").write_text(trainer.args.to_json_string())
trainer.save_metrics("train",trainer.train().metrics)
trainer.save_metrics("eval",trainer.evaluate())
model.save_pretrained(str(out/"adapter"))
tokenizer.save_pretrained(str(out/"adapter"))
if "--merged" in sys.argv:
    model.save_pretrained_gguf(str(out/"gguf"),tokenizer,quantization_method="q4_k_m")
