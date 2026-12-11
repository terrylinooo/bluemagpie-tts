# Troubleshooting

- **Model download stalls.** If `hf download` stalls on the 7.8 GB `pytorch_model.bin`, setup clears the `.incomplete` file and resumes with `curl -L -C -`, checking `x-linked-size`. If needed, rerun the same `setup ... --yes` command.
- **Python 3.13 fails.** Use the [environment created by setup](hardware.md).
- **`missing keys: []... unexpected: ['stop_context_gate', 'spk_vox_gate', ...]`.** This load warning is harmless.
- **Garbled line.** Check [line length and punctuation](voices.md#text-and-batches) and try more seeds.
- **Clone sounds unlike the speaker.** Try a cleaner, longer recording or [combine clips](voices.md#speaker-vectors).
- **Only raw WAV.** Install `ffmpeg` and generate again.
- **`--verify needs Whisper`.** Preview `setup --whisper`, then rerun with `--yes` after approval.

## Intel GPU

- **`ValueError: Unsupported device 'xpu'`.** Use the skill's [worker](hardware.md#intel-gpu-patch) to enable XPU.
- **PyTorch cannot see Intel graphics.** Install Level Zero (Arch: `sudo pacman -S intel-compute-runtime`), then rerun `setup --device xpu --yes` if the setup plan was approved.
- **`GPU_NOT_VISIBLE` in an agent sandbox.** Get approval to run outside the sandbox, use `--device cpu`, or offer the script-specific Codex rule.

Print the rule with `python3 scripts/bluemagpie_tts.py codex-rule` from this repository, or use the default Codex install path.

```bash
python3 ~/.agents/skills/bluemagpie-tts/scripts/bluemagpie_tts.py codex-rule
```

Show the rule to the user. To enable it, save it as `~/.codex/rules/bluemagpie-tts.rules` and restart Codex. This rule is specific to Codex.
