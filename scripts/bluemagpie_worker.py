"""Runs inside the BlueMagpie-TTS virtual environment. Loads the model once, then generates every job.

stdin : {"task": "generate" | "centroid", "model_dir": "...", "device": "auto|cuda|xpu|mps|cpu", "fp32": false,
         "voice": {"builtin": "female_voice"} | {"ref": "/abs.wav"} | {"centroid": "/abs.pt"} | {"refs": [...]} (vector from clips),
         "mix": ["hung_yi_lee", 0.2] | null, "save": "/abs.pt" (centroid task),
         "jobs": [{"text": "...", "cfg": 2.0, "steps": 10, "seed": 1, "out": "/abs.wav"}]}
stdout: one JSON event per line: {"event": "loaded", ...} / {"event": "done", "job": {...}} / {"event": "saved", ...}
"""
import json
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")


def emit(**kw):
    print(json.dumps(kw, ensure_ascii=False), flush=True)


def main():
    req = json.load(sys.stdin)
    import torch
    dev = req.get("device", "auto")
    if dev == "auto":
        dev = ("cuda" if torch.cuda.is_available() else "xpu" if hasattr(torch, "xpu") and torch.xpu.is_available()
               else "mps" if torch.backends.mps.is_available() else "cpu")
    D = Path(req["model_dir"])
    voice = req.get("voice") or {}

    def extract(paths):
        from bluemagpie.centroid import extract_speaker_centroid
        return extract_speaker_centroid(paths, device="cuda" if dev == "cuda" else "cpu").float()

    if req.get("task") == "centroid":
        c = extract(voice["refs"])
        torch.save(c, req["save"])
        emit(event="saved", path=req["save"], dim=int(c.numel()))
        return

    import soundfile as sf
    from transformers import PreTrainedTokenizerFast
    import bluemagpie.model as _bm
    from bluemagpie import BlueMagpieModel

    # The official code accepts cuda / mps / cpu only. The same torch code runs on an Intel GPU (xpu),
    # so allow that device name without changing the official code.
    _orig = _bm.resolve_runtime_device
    _bm.resolve_runtime_device = lambda d, c=None: "xpu" if str(d).startswith("xpu") else _orig(d, c)
    if req.get("fp32"):
        _bm.pick_runtime_dtype = lambda d, c: "float32"

    t0 = time.time()
    m = BlueMagpieModel.from_local(str(D), tokenizer=PreTrainedTokenizerFast(tokenizer_file=str(D / "tokenizer.json")),
                                   training=False, device=dev)
    emit(event="loaded", secs=round(time.time() - t0, 1), device=dev)

    def builtin(name):
        tb = torch.load(D / "checkpoints/speaker_centroids.pt", map_location="cpu", weights_only=True)
        if name not in tb["speaker_ids"]:
            raise SystemExit(f"No built-in voice {name}; available: {', '.join(tb['speaker_ids'])}")
        return tb["centroids"][tb["speaker_ids"].index(name)].float()

    kw = {}
    mix = req.get("mix")
    if "centroid" in voice or "refs" in voice:
        c = torch.load(voice["centroid"], map_location="cpu", weights_only=True).float() if "centroid" in voice \
            else extract(voice["refs"])
        if mix:
            # normalise both, weight them, keep the length of the user's vector
            o = builtin(mix[0])
            w = float(mix[1])
            mixed = (1 - w) * c / c.norm() + w * o / o.norm()
            c = mixed / mixed.norm() * c.norm()
        kw["speaker_centroid"] = c
    elif "ref" in voice:
        kw["reference_wav_path"] = voice["ref"]
    else:
        kw["speaker_centroid"] = builtin(voice.get("builtin") or "female_voice")

    for job in req["jobs"]:
        torch.manual_seed(job["seed"])
        t = time.time()
        w = m.generate(target_text=job["text"], cfg_value=job["cfg"], inference_timesteps=job["steps"], **kw)
        w = w.squeeze().float().cpu().numpy()
        sf.write(job["out"], w, m.sample_rate)
        emit(event="done", job={**job, "ok": True, "sample_rate": m.sample_rate, "secs": round(time.time() - t, 2),
                                "audio_secs": round(len(w) / m.sample_rate, 2)})


if __name__ == "__main__":
    main()
