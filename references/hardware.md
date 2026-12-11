# Hardware and storage

| Setup device | Requirements |
|---|---|
| `xpu` | Intel graphics, including integrated GPUs, with Intel compute runtime (Level Zero) |
| `cuda` | NVIDIA GPU |
| `mps` | Mac with Apple Silicon |
| `cpu` | CPU inference runs slower |

Setup uses `uv` to create a Python 3.12 environment with PyTorch. Upstream supports Python 3.10–3.12. Generation with `--device auto` tries `cuda`, `xpu`, `mps`, then `cpu`.

## macOS

- Apple Silicon: `setup --device auto` selects `mps` and installs the standard macOS PyTorch build from PyPI. Install the tools first with `xcode-select --install` (git) and `brew install uv ffmpeg`. On MPS the model runs in float32, and generation sets `PYTORCH_ENABLE_MPS_FALLBACK=1` so the few operations MPS lacks run on the CPU. Upstream measures RTF about 1.1 on MPS. `--device cpu` also works.
- Intel Macs are not supported: BlueMagpie-TTS needs PyTorch 2.3 or later, which has no Intel macOS build.

## Measured speed on Intel Core Ultra 5 322 integrated graphics

| Workload | Time |
|---|---|
| 1.8-second line, 10 steps | about 6 s |
| 4-second line, 10 steps | about 9 s |
| Built-in voice, standard test lines | 15–20 s per line |
| Direct clone | about 7 s per line on average |
| 4.5-second line, 25 steps | 16–21 s |
| Model load | 11–20 s |

## Downloads and paths

- Runtime, code and [public model](https://huggingface.co/OpenFormosa/BlueMagpie-TTS) are stored in `~/.local/share/bluemagpie-tts` (about 8 GB for the model, no account needed). Override with `BLUEMAGPIE_HOME`. An existing v0.1 install in `~/tts/bluemagpie-tts` is picked up automatically.
- Whisper large-v3 (`--whisper`, about 3 GB) goes in `~/.cache/huggingface`. Override with `HF_HOME`.

## Intel GPU patch

Upstream `resolve_runtime_device` accepts `cuda`, `mps` and `cpu`. The worker enables `xpu` at runtime.

```python
import bluemagpie.model as _bm
_orig = _bm.resolve_runtime_device
_bm.resolve_runtime_device = lambda d, c=None: "xpu" if str(d).startswith("xpu") else _orig(d, c)
```
