# WAN After Hours

Run from the archive root in PowerShell with Ollama running and Gradio 6.4 installed.

    python simulator/archive.py
    python simulator/app.py

Open http://127.0.0.1:7867. Rebuild the index only when the archive changes. Windows data lives under ~/WAN-Local. The model picker refreshes on restart. Use local models only. Generated dialogue is fiction. Search uses keyword matches across all years and shows approximate passage start times.

Launch with `simulator/start.ps1` from PowerShell. The installed runtime uses llama.cpp b13548 (Windows Vulkan x64) in ~/WAN-Local/runtime alongside the local qwen2.5:7b weights managed by Ollama. Keep this base model installed. The application starts llama-server on 127.0.0.1 port 8079 and prefers WAN Archive. This process stays running after the browser closes. Check server.log for startup issues. The models are experimental and use machine-labeled data. Two example exchanges in examples.txt are used for style prompting.

## Saved models

Each version in ~/WAN-Local/models has a PEFT adapter, its GGUF equivalent, a model card and checksums. These are alternative formats for the same weights. The runtime uses the copies named by version in ~/WAN-Local. Only one adapter is active per generation. Use the model menu to compare them. The private Hugging Face repositories are under willtheorangeguy/wan-after-hours-qwen2.5-7b- followed by the version.

| Version | Training episodes | Examples | Evaluation loss | WSL run |
|---|---:|---:|---:|---|
| pilot | 8 | 105 | 2.987 | wan-6038e2a748b0 |
| fifty | 50 | 147 | 2.870 | wan-561a09eaa49a |
| threehundred | 300 | 397 | 2.841 | wan-4a34f70591c4 |
| archive | 736 | 833 | 2.761 | wan-c6045d3f3aba |

The same 36 examples from two 2026 episodes were used to compare runs. Loss measures next-token prediction. It does not establish likeness, accuracy of attribution or performance on earlier eras. The two largest runs also used a lower learning rate and explicit turn-count prompts, so size alone cannot explain the differences.

### What the application adds

The default Archive setting uses adapter scale 0.55. Ollama first prepares a short discussion brief with the local Qwen base model. The trained runtime writes the exchange with a grammar that alternates host labels and limits each reply to two sentences. The grammar can affect punctuation and phrasing. Fixed excerpts are omitted for trained models because earlier tests found copying. Historical context comes from up to three distinct episodes ranked by keyword coverage and title matches.

On 20 prompts without retrieval the full-strength archive adapter alone produced exactly six labeled turns only twice. With the app's brief and turn constraints all 20 tests had six alternating turns. None contained a repeated eight-word sequence or a 15-word match to an archive training example in that run. These are limited checks. They do not establish factual accuracy or rule out memorization. The full 20-topic run preceded a follow-up clarification for the ambiguous phrase Subscription Windows.

## Archive sampling

The ten-episode pilot below supplies reference speech. Run expand.py to score short windows in the remaining episodes with CAM++ and TitaNet. Then run screen.py with Qwen available in Ollama. For episodes with no accepted example, repeat with expand.py --retry followed by screen.py. For fallback single-host samples use expand.py --solo and screen.py --solo, optionally adding --retry to the extraction command. Extraction caches and screening decisions are local.

Run stage.py with a fresh version name and --solo to freeze a dataset in ~/WAN-Local/runs. Two-host excerpts take precedence over solo replies. The archive run includes 731 exchanges and 102 solo replies. Eight recordings yielded no suitable sample. The two held-out shows are excluded from adapter training. Retrieval can still use all shows.

Use train.py with that run directory and --turns inside the WSL environment. Each run starts from the base weights. A dataset hash identifies the output directory. benchmark.py accepts version names and measures raw output on 20 prompts. check_app.py tests deployed adapters with the same topics, retrieval disabled, and the application's turn grammar enabled. The results in ~/WAN-Local/bench are cached by version. Use a fresh version for any new experiment.

## Automatic pilot without a Hugging Face account

The local pilot uses two public ONNX models from the [sherpa-onnx speaker recognition release](https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models). In ~/WAN-Local on Windows, speaker.onnx is 3dspeaker_speech_campplus_sv_en_voxceleb_16k.onnx and verify.onnx is nemo_en_titanet_small.onnx. The deps folder contains sherpa-onnx. Python also needs numpy and scikit-learn. Run from the archive root.

    python simulator/pilot.py
    python simulator/cluster.py 3600 2 3 4 5 6 7 8 9 0 1
    python simulator/provisional.py
    python simulator/topics.py
    python simulator/validate.py

These commands rebuild derived data. They rely on the original manifest, especially the October 16, 2026 opening exchange in position 3. Recheck the reference timestamps and cluster assignments if changing episodes. CAM++ groups voices on transcript boundaries. Qwen screens candidates and drafts topic labels. TitaNet cross-checks speaker assignments. Neither model guarantees correct labels. Short interjections can be missed. This experimental run uses automatic/filtered/checked under WAN-Local as the training input. Keep it separate from manually reviewed data. Episodes 0 and 1 are excluded from clustering and training.

## Manual pilot

Run python simulator/pilot.py to see the ten audio paths. Check both hosts are present before reviewing. Entries 0 and 1 are held out. Review one episode at a time.

- For manual labeling run python simulator/review.py 2 100 to start episode 2 at row 100. Use x for guest speech, mixed speakers, sponsor segments and unclear audio. Inspect and correct transcription errors in the CSV with the reviewer closed.
- For automatic clustering first obtain Community-1 access on Hugging Face. Before creating a manual CSV, run uv run --no-project --python 3.12 --with whisperx==3.8.6 python simulator/pilot.py 2 with CUDA PyTorch and ffmpeg available. This writes anonymous clusters and leaves host blank. Review with the same command as above. Each episode has independent clusters. Existing CSVs are protected from replacement by the clustering step.
- Enter a short topic on the first row of each clean exchange. Leave topic empty for subsequent rows. Use at most 12 consecutive segments per exchange. Blank hosts and pauses over five seconds break an exchange. Aim for varied two-host discussions. Check a random 100 retained labels against audio and correct errors before training. Require at least 95 correct.
- Run python simulator/pilot.py export after reviewing all ten. This creates train.jsonl, eval.jsonl and examples.txt. Examples are loaded automatically on the next request.

## Training and evaluation

In Ubuntu WSL with the wan-train environment installed, copy train.py into the Linux home directory and run

    ~/wan-train/bin/python ~/train.py "/mnt/c/Users/<Windows username>/WAN-Local"

The dataset hash names the run directory. Keep the adapter and metrics. For this run the WSL directory is ~/wan-6038e2a748b0. For adapter export use llama.cpp's converter with only the original unquantized Qwen2.5-7B-Instruct config.json in ~/wan-config. The optional --merged training flag attempts a much larger full model download and is unnecessary for this runtime.

    ~/wan-train/bin/python ~/wan-convert/convert_lora_to_gguf.py --base ~/wan-config --outfile pilot.gguf --outtype f16 ~/wan-6038e2a748b0/adapter

Place the exported file under ~/WAN-Local on Windows and restart the pilot server when changing adapters. Ollama 0.40.25 rejects separate LoRA adapters.

Run python simulator/compare.py "WAN Pilot · Qwen 7B" and repeat with qwen2.5:7b. Outputs are cached by model and topic, so move previous results aside when changing prompts. False means plain prompting and True means style prompting with available examples. Retrieval stays off to avoid holdout leakage. Compare speaker consistency, humour, flow, relevance, repetition and verbatim recall blind across 20 topics before expanding.
