#!/usr/bin/env python3
"""bluemagpie-tts CLI: read lines in Taiwanese Mandarin with BlueMagpie-TTS on your own computer.

Subcommands
  doctor        Read-only check: hardware, disk, tools, what is installed.
  setup         Show an install plan; with --yes, install the runtime and download the model.
  say           Read text with a built-in voice (female_voice, hung_yi_lee).
  clone         Read text in the voice of a reference recording (no transcript needed) or a speaker vector.
  centroid      Compute a speaker vector (.pt) from one or more recordings of the same person.
  codex-rule    Print a Codex rule so the Intel GPU works inside Codex.

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
The model runs inside the runtime's own virtual environment (scripts/bluemagpie_worker.py).
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

SKILL = "bluemagpie-tts"
SKILL_VERSION = "0.2.0"
SKILL_DIR = Path(__file__).resolve().parent.parent
OUT_DEFAULT = f"{SKILL}-output"


def _home() -> Path:
    env = os.environ.get("BLUEMAGPIE_HOME")
    if env:
        return Path(env).expanduser()
    legacy = Path.home() / "tts" / SKILL  # location used by v0.1
    return legacy if legacy.exists() else Path.home() / ".local/share" / SKILL


HOME = _home()
STATE = HOME / "state.json"
VENV = HOME / ".venv"
MODEL_DIR = HOME / "models" / "BlueMagpie-TTS"
REPO_URL = "https://github.com/OpenFormosa/BlueMagpie-TTS"
HF_MODEL = "OpenFormosa/BlueMagpie-TTS"
BIG_FILE = "pytorch_model.bin"
VOICES = ["female_voice", "hung_yi_lee"]
SAMPLE_RATE = 48000
END = "。！？.!?…」』）)"
WHISPER_MODEL = "large-v3"
WHISPER_REPO = "Systran/faster-whisper-large-v3"
WHISPER_PKGS = ["faster-whisper", "av<16", "opencc-python-reimplemented", "pypinyin"]
TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse")


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:40].strip("-")) or "line"


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def runtime_ok() -> bool:
    return (VENV / "bin/python").exists()


def model_ok() -> bool:
    return (MODEL_DIR / BIG_FILE).exists() and (MODEL_DIR / "checkpoints/speaker_centroids.pt").exists()


def hf_cache() -> Path:
    return Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")).expanduser()


def whisper_ready() -> bool:
    return (hf_cache() / "hub" / ("models--" + WHISPER_REPO.replace("/", "--"))).exists()


# ---------------------------------------------------------------- doctor
def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except Exception:
        info["ram_gb"] = None
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    info["tools"] = {t: bool(shutil.which(t)) for t in ("git", "uv", "curl", "ffmpeg")}
    gpus = []
    if shutil.which("nvidia-smi") and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0:
        gpus.append("nvidia")
    if info["os"] == "Linux":
        for v in Path("/sys/class/drm").glob("card*/device/vendor"):
            if v.read_text().strip() == "0x8086" and "intel" not in gpus:
                gpus.append("intel")
    mac_arm = (info["os"], info["arch"]) == ("Darwin", "arm64")
    if mac_arm:
        gpus.append("apple-mps")
    info["gpus"] = gpus
    if mac_arm:
        info["recommended"] = "mps"
        info["why"] = "Apple Silicon: BlueMagpie-TTS runs on the GPU through PyTorch MPS (cpu also works)."
    elif info["os"] == "Darwin":
        info["recommended"] = "none"
        info["why"] = ("Intel Macs are not supported: BlueMagpie-TTS needs PyTorch 2.3 or later, which has no Intel "
                       "macOS build. Use a Mac with Apple Silicon or a Linux machine.")
    elif info["os"] != "Linux":
        info["recommended"] = "none"
        info["why"] = "This skill's setup targets Linux and macOS. On Windows, use WSL2 (Ubuntu)."
    elif "nvidia" in gpus:
        info["recommended"] = "cuda"
        info["why"] = "NVIDIA GPU found: cuda is officially supported."
    elif "intel" in gpus:
        info["recommended"] = "xpu"
        info["why"] = ("Intel GPU found: xpu runs the model on it (about 6-9 s per short line). It needs the Intel "
                       "compute runtime (Level Zero; Arch: intel-compute-runtime).")
    else:
        info["recommended"] = "cpu"
        info["why"] = "No supported GPU found: the CPU works, more slowly."
    return info


def cmd_doctor(a) -> int:
    info = detect()
    st = load_state()
    inst = {"home": str(HOME), "runtime": runtime_ok(), "device": st.get("device"), "model": model_ok(),
            "whisper": whisper_ready()}
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "system": info, "installed": inst}, indent=2))
        return 0
    say(f"{SKILL} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none detected'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Home       {HOME}")
    say(f"Runtime    {('installed' + (' (' + inst['device'] + ')' if inst['device'] else '')) if inst['runtime'] else 'not installed'}")
    say(f"Model      {'downloaded' if inst['model'] else 'not downloaded'}")
    say(f"Whisper    {'ready (--verify)' if inst['whisper'] else 'not downloaded (only needed for --verify)'}")
    say(f"Suggested  {info['recommended']}: {info['why']}")
    if not (inst["runtime"] and inst["model"]):
        say("Next       run setup (it shows the plan first and changes nothing without --yes).")
    return 0


# ---------------------------------------------------------------- setup
def plan(device: str, whisper: bool) -> dict:
    p = {"device": device, "home": str(HOME), "steps": [], "downloads": [], "notes": []}
    if not (HOME / "repo/.git").exists():
        p["steps"].append(f"git clone --depth 1 {REPO_URL} -> {HOME / 'repo'}")
    p["steps"].append(f"{'update' if runtime_ok() else 'create'} {VENV} (Python 3.12; 3.10-3.12 are supported, 3.13 is not)")
    mac = platform.system() == "Darwin"
    p["steps"].append("install PyTorch (macOS build from PyPI, with MPS)" if mac else
                      {"xpu": "install PyTorch for Intel GPU (XPU)", "cpu": "install PyTorch (CPU build)",
                       "cuda": "install PyTorch (CUDA build from PyPI)"}[device])
    p["steps"].append("install BlueMagpie-TTS with [clone] (speechbrain, for speaker vectors) and soundfile; "
                      "pip fetches the barbet package from GitHub")
    if not model_ok():
        p["downloads"].append({"what": f"{HF_MODEL} (public, no account needed; the large file is the 7.8 GB {BIG_FILE})",
                               "size": "about 8 GB", "to": str(MODEL_DIR)})
    if whisper and not whisper_ready():
        p["downloads"].append({"what": f"Whisper {WHISPER_MODEL} for --verify", "size": "about 3 GB", "to": str(hf_cache())})
    if device == "xpu":
        p["notes"].append("The Intel GPU needs the compute runtime (Level Zero). Arch: sudo pacman -S intel-compute-runtime")
    if mac:
        p["notes"].append("macOS tools: xcode-select --install (git), brew install uv ffmpeg.")
    if device == "mps":
        p["notes"].append("On MPS the model runs in float32 and PYTORCH_ENABLE_MPS_FALLBACK=1 is set, "
                          "so the few operations MPS lacks run on the CPU.")
    p["notes"].append(f"If the Hugging Face download stalls on {BIG_FILE}, setup resumes it with curl until the size matches.")
    p["writes"] = [str(HOME)] + ([str(hf_cache())] if whisper else [])
    return p


def print_plan(p: dict) -> None:
    say(f"Setup plan  device={p['device']}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:" if p["downloads"] else "Downloads: none")
    for d in p["downloads"]:
        say(f"  - {d['what']} ({d['size']}) -> {d['to']}")
    for n in p["notes"]:
        say(f"Note: {n}")


def download_model() -> None:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    hf = VENV / "bin/hf"
    if run([str(hf), "download", HF_MODEL, "--local-dir", str(MODEL_DIR)]).returncode != 0:
        say("hf download did not finish; resuming the large file with curl")
    # hf download can stall in the middle of the 7.8 GB file: resume with curl until the size matches
    url = f"https://huggingface.co/{HF_MODEL}/resolve/main/{BIG_FILE}"
    head = run(["curl", "-sIL", url], capture_output=True).stdout
    sizes = re.findall(r"(?im)^x-linked-size:\s*(\d+)", head)
    want = int(sizes[-1]) if sizes else None
    target = MODEL_DIR / BIG_FILE
    for _ in range(40):
        have = target.stat().st_size if target.exists() else 0
        if (want and have == want) or (not want and have > 0):
            break
        for inc in (MODEL_DIR / ".cache/huggingface/download").glob("*.incomplete"):
            inc.unlink()
        run(["curl", "-L", "-C", "-", "--retry", "5", "--speed-limit", "100000", "--speed-time", "30", "-sS",
             "-o", str(target), url])
    if not model_ok():
        raise SystemExit("model download is incomplete; run the same setup command again to resume")


def cmd_setup(a) -> int:
    info = detect()
    mac = info["os"] == "Darwin"
    if info["recommended"] == "none":
        raise SystemExit(info["why"])
    device = info["recommended"] if a.device == "auto" else a.device
    if mac and device in ("xpu", "cuda"):
        raise SystemExit(f"{device} is not available on macOS. Use --device auto (mps) or cpu.")
    if device == "mps" and not mac:
        raise SystemExit("mps needs a Mac with Apple Silicon.")
    p = plan(device, a.whisper)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    miss = [t for t in ("git", "uv", "curl", "ffmpeg") if not shutil.which(t)]
    if miss:
        raise SystemExit(f"missing tools: {', '.join(miss)}")
    HOME.mkdir(parents=True, exist_ok=True)
    if not (HOME / "repo/.git").exists():
        run(["git", "clone", "--depth", "1", REPO_URL, str(HOME / "repo")], check=True)
    py = VENV / "bin/python"
    if not py.exists():
        run(["uv", "venv", "-p", "3.12", str(VENV)], check=True)
    idx = [] if mac else {"xpu": ["--index-url", "https://download.pytorch.org/whl/xpu"],
                          "cpu": ["--index-url", "https://download.pytorch.org/whl/cpu"], "cuda": []}[device]
    run(["uv", "pip", "install", "-p", str(py), "torch", "torchaudio", *idx], check=True)
    run(["uv", "pip", "install", "-p", str(py), "-e", f"{HOME / 'repo'}[clone]", "soundfile"], check=True)
    r = run([str(py), "-c", "import torch, bluemagpie; print(torch.__version__, "
             "'xpu', hasattr(torch,'xpu') and torch.xpu.is_available(), 'cuda', torch.cuda.is_available(), "
             "'mps', torch.backends.mps.is_available())"],
            capture_output=True)
    say(r.stdout.strip())
    if device == "xpu" and "xpu True" not in r.stdout:
        say("Warning: PyTorch cannot see the Intel GPU. Install the Intel compute runtime (Level Zero) or use --device cpu.")
    if device == "mps" and "mps True" not in r.stdout:
        say("Warning: PyTorch cannot use MPS. Update macOS (MPS needs macOS 12.3 or later) or use --device cpu.")
    if not model_ok():
        download_model()
    if a.whisper and not whisper_ready():
        say(f"Downloading Whisper {WHISPER_MODEL} ...")
        cmd = ["uv", "run", "--no-project", "--python", "3.12"] + sum([["--with", x] for x in WHISPER_PKGS], []) + \
              ["python", "-c", f"from faster_whisper import WhisperModel; WhisperModel('{WHISPER_MODEL}', device='cpu', compute_type='int8')"]
        if run(cmd).returncode != 0:
            raise SystemExit("Whisper download failed")
    STATE.write_text(json.dumps({"device": device, "skill_version": SKILL_VERSION,
                                 "installed_at": dt.datetime.now().isoformat(timespec="seconds")}, indent=2))
    say(f"\nReady. device={device}, model={MODEL_DIR}")
    return 0


# ---------------------------------------------------------------- worker
def worker_env() -> dict:
    env = {**os.environ, "HF_HUB_OFFLINE": "1"}
    if platform.system() == "Darwin":
        env.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")  # ops MPS lacks run on the CPU
    return env


def worker(payload: dict, on_event) -> str:
    p = subprocess.Popen([str(VENV / "bin/python"), str(SKILL_DIR / "scripts" / "bluemagpie_worker.py")], text=True,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         env=worker_env())
    p.stdin.write(json.dumps(payload))
    p.stdin.close()
    for line in p.stdout:
        try:
            on_event(json.loads(line))
        except ValueError:
            continue
    err = p.stderr.read()
    p.wait()
    return err


def need_runtime() -> None:
    if not runtime_ok():
        raise SystemExit("The runtime is not installed. Run: setup")
    if not model_ok():
        raise SystemExit("The BlueMagpie-TTS model is not downloaded. Run: setup")


def cmd_centroid(a) -> int:
    refs = [str(Path(r).resolve()) for r in a.ref]
    for r in refs:
        if not Path(r).is_file():
            raise SystemExit(f"Recording not found: {r}")
    out = str(Path(a.out).resolve())
    if a.dry_run:
        say(f"Dry run: speaker vector from {len(refs)} recording(s) -> {out}")
        for r in refs:
            say(f"  {r}")
        say(f"runtime: {VENV / 'bin/python'}" + ("" if runtime_ok() else "  NOT INSTALLED (run setup)"))
        return 0
    need_runtime()
    res = {}
    err = worker({"task": "centroid", "model_dir": str(MODEL_DIR), "device": a.device, "voice": {"refs": refs}, "save": out},
                 lambda ev: res.update(ev) if ev.get("event") == "saved" else None)
    if not res:
        raise SystemExit("Could not compute the speaker vector:\n" + err[-1500:])
    say(f"Saved speaker vector {out} (dim {res['dim']}).")
    say("This file is the speaker's voiceprint: keep it private, never commit or share it.")
    return 0


# ---------------------------------------------------------------- generate
def load_jobs(a) -> list[dict]:
    if a.jobs:
        jobs = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
        for i, j in enumerate(jobs, 1):
            j.setdefault("id", f"line-{i:02d}")
        return jobs
    if a.text_file:
        lines = [l.strip() for l in Path(a.text_file).read_text(encoding="utf-8").splitlines() if l.strip()]
    elif a.text:
        lines = [a.text.strip()]
    else:
        raise SystemExit("Text is required (--text, --text-file or --jobs)")
    base = slugify(a.name or "line")
    return [{"id": base if len(lines) == 1 else f"{base}-{i:02d}", "text": t} for i, t in enumerate(lines, 1)]


def model_text(t: str) -> str:
    t = t.replace("\n", " ").strip()
    return t if not t or t[-1] in END else t + "。"  # a line without final punctuation is easily garbled


def postprocess(raw: Path, outdir: Path, stem: str, formats: list[str]) -> dict:
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if not shutil.which("ffmpeg"):
        return files
    wav = outdir / f"{stem}.wav"
    # loudnorm resamples to 192 kHz internally, so set the output rate back to the model's 48 kHz
    af = TRIM + ",loudnorm=I=-16:TP=-1.5:LRA=11"
    if run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", af, "-ar", str(SAMPLE_RATE), str(wav)],
           capture_output=True).returncode != 0:
        return files
    files["wav"] = wav.name
    for fmt in formats:
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        out = outdir / f"{stem}.{fmt}"
        if run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), *codec, str(out)], capture_output=True).returncode == 0:
            files[fmt] = out.name
    return files


def voice_label(v: dict, mix) -> str:
    if "builtin" in v:
        s = f"built-in voice {v['builtin']}"
    elif "centroid" in v:
        s = f"speaker vector {Path(v['centroid']).name}"
    else:
        s = f"cloned from {', '.join(Path(r).name for r in v.get('refs', []))}"
    return s + (f" + {mix[0]} {mix[1]:.0%}" if mix else "")


def preview_page(outdir: Path, m: dict) -> None:
    rows = []
    for it in m["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        v = it.get("verify")
        vtxt = "" if not v else (" · Whisper OK" if v.get("ok") else f" · Whisper heard: {html.escape(v.get('heard', ''))}")
        rows.append(f"<tr><td>{html.escape(it['id'])}<br><small>seed {it['seed']} · cfg {it['cfg']} · {it['steps']} steps{vtxt}</small></td>"
                    f"<td>{html.escape(it['text'])}</td><td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td></tr>")
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(m['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}td{padding:6px 10px;vertical-align:top}"
            "tr:nth-child(even){background:#f6f6f6}</style>"
            f"<h1>{html.escape(m['name'])}</h1><p>BlueMagpie-TTS · {html.escape(m['device'])} · {html.escape(m['voice_label'])}</p>"
            f"<table>{''.join(rows)}</table>"
            "<p><small>Generated locally with BlueMagpie-TTS (Apache-2.0). Sharing this page also shares the text.</small></p>")
    (outdir / "index.html").write_text(page, encoding="utf-8")


def parse_mix(v: str | None):
    if not v:
        return None
    name, _, w = v.rpartition(":")
    if name not in VOICES or not w:
        raise SystemExit(f"--mix must look like hung_yi_lee:0.2 (voices: {', '.join(VOICES)})")
    w = float(w)
    if not 0 < w < 1:
        raise SystemExit("--mix weight must be between 0 and 1")
    return [name, w]


def cmd_generate(a) -> int:
    jobs = load_jobs(a)
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    mix = parse_mix(getattr(a, "mix", None))
    if a.cmd == "say":
        voice = {"builtin": a.voice}
    else:
        if not a.ref and not a.centroid:
            raise SystemExit("clone needs --ref (a recording) or --centroid (a speaker vector)")
        for r in (a.ref or []) + ([a.centroid] if a.centroid else []):
            if not Path(r).is_file():
                raise SystemExit(f"File not found: {r}")
        if a.centroid:
            voice = {"centroid": str(Path(a.centroid).resolve())}
        elif mix:
            voice = {"refs": [str(Path(r).resolve()) for r in a.ref]}
        else:
            voice = {"ref": str(Path(a.ref[0]).resolve()), "refs": [str(Path(a.ref[0]).resolve())]}
    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)
    name = slugify(a.name or jobs[0]["text"])
    label = voice_label(voice, mix)
    tasks = [{"id": j["id"], "text": j["text"], "model_text": model_text(j["text"]), "cfg": j.get("cfg", a.cfg),
              "steps": j.get("steps", a.steps), "seed": s} for j in jobs for s in seeds]

    if a.dry_run:
        say(f"Dry run: {len(jobs)} line(s) x {a.n} take(s) = {len(tasks)}, seeds {seeds}, device {a.device}")
        say(f"runtime: {VENV / 'bin/python'}" + ("" if runtime_ok() else "  NOT INSTALLED (run setup)"))
        say(f"model:   {MODEL_DIR if model_ok() else 'NOT DOWNLOADED (run setup)'}")
        say(f"voice:   {label}")
        for t in tasks:
            say(f"  {t['id']} seed {t['seed']}: cfg {t['cfg']}, {t['steps']} steps | {t['model_text']}")
        say(f"Output would go to ./{a.out_dir or OUT_DEFAULT}/<time>-{name}/")
        return 0

    need_runtime()
    if a.verify and not whisper_ready():
        raise SystemExit("--verify needs Whisper. Run: setup --whisper (plan), then with --yes")
    outdir = Path(a.out_dir or OUT_DEFAULT).resolve() / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
    while outdir.exists():
        outdir = outdir.with_name(outdir.name + "-x")
    (outdir / "raw").mkdir(parents=True)
    for t in tasks:
        t["out"] = str(outdir / "raw" / f"{t['id']}-seed{t['seed']}.wav")
    wvoice = {k: v for k, v in voice.items() if not (k == "refs" and "ref" in voice)}
    payload = {"task": "generate", "model_dir": str(MODEL_DIR), "device": a.device, "fp32": a.fp32, "voice": wvoice,
               "mix": mix, "jobs": [{"text": t["model_text"], "cfg": t["cfg"], "steps": t["steps"], "seed": t["seed"],
                                     "out": t["out"]} for t in tasks]}
    say(f"Generating {len(tasks)} take(s) with BlueMagpie-TTS ({label}) ...")
    done, load = {}, {}

    def on(ev):
        if ev.get("event") == "loaded":
            load.update(ev)
            say(f"  model loaded on {ev['device']} ({ev['secs']} s)")
        elif ev.get("event") == "done":
            done[ev["job"]["out"]] = ev["job"]
            say(f"  {Path(ev['job']['out']).stem}: done ({ev['job']['secs']} s)")

    t0 = time.time()
    err = worker(payload, on)
    gpu_hidden = a.device == "xpu" and ("No XPU devices" in err or "_xpu_init" in err)
    if gpu_hidden:
        say("  GPU_NOT_VISIBLE: PyTorch cannot see the Intel GPU. If an agent sandbox runs this command, run it outside\n"
            "  the sandbox, or use --device cpu. Codex users can allow it permanently: see `codex-rule`.")
    items = []
    for t in tasks:
        r = done.get(t["out"])
        it = {k: t[k] for k in ("id", "text", "model_text", "cfg", "steps", "seed")}
        it["ok"] = bool(r)
        if r:
            it.update(gen_secs=r["secs"], audio_secs=r["audio_secs"])
            it["files"] = postprocess(Path(t["out"]), outdir, f"{t['id']}-seed{t['seed']}", a.formats)
        else:
            it["error"] = ("GPU_NOT_VISIBLE: " if gpu_hidden else "") + err[-800:]
        items.append(it)

    if a.verify:
        ok_items = [i for i in items if i["ok"]]
        cmd = ["uv", "run", "--offline", "--no-project", "--python", "3.12"] + sum([["--with", x] for x in WHISPER_PKGS], []) + \
              ["python", "-I", str(SKILL_DIR / "scripts" / "verify.py")]
        vin = {"mode": "check", "model": WHISPER_MODEL, "aliases": a.aliases,
               "items": [{"file": str(outdir / (i["files"].get("wav") or i["files"]["raw_wav"])), "text": i["text"],
                          "lang": a.lang} for i in ok_items]}
        r = run(cmd, input=json.dumps(vin), capture_output=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
        res = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]
        if not res:
            say("  Whisper failed:\n" + r.stderr[-800:])
        for i, v in zip(ok_items, res):
            i["verify"] = v

    manifest = {"skill": SKILL, "skill_version": SKILL_VERSION, "created": dt.datetime.now().isoformat(timespec="seconds"),
                "name": name, "mode": a.cmd, "model": str(MODEL_DIR), "device": load.get("device", a.device),
                "precision": "float32" if a.fp32 or load.get("device") == "mps" else "bfloat16", "request": a.request or "",
                "voice": voice, "mix": mix, "voice_label": label, "seeds": seeds, "load_secs": load.get("secs"),
                "total_secs": round(time.time() - t0, 1),
                "post": {"enabled": bool(shutil.which("ffmpeg")), "trim": True, "fade_out_ms": 30, "loudness_lufs": -16,
                         "sample_rate": SAMPLE_RATE, "formats": ["wav", *a.formats]},
                "items": items}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    ok = [i for i in items if i["ok"]]
    if ok:
        preview_page(outdir, manifest)
    say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
    for i in ok:
        v = i.get("verify")
        tag = "" if not v else ("  [Whisper OK]" if v.get("ok") else f"  [Whisper heard: {v.get('heard', '')}]")
        say(f"  {i['id']} seed {i['seed']}: " + ", ".join(x for k, x in i["files"].items() if k != "raw_wav") + tag)
    if ok:
        say(f"  preview: {outdir / 'index.html'}")
    if not ok and err:
        say(err[-1500:])
    if not shutil.which("ffmpeg"):
        say("  (ffmpeg not found: kept the raw WAV files only)")
    return 0 if len(ok) == len(items) else 1


# ---------------------------------------------------------------- codex rule
def cmd_codex_rule(a) -> int:
    script = Path(__file__)
    paths = sorted({str(script.resolve()), str(script.absolute())})
    say(f"# Save as ~/.codex/rules/{SKILL}.rules, then restart Codex.")
    say("# Lets Codex run this script outside its sandbox without asking, so it can use the Intel GPU.")
    for pth in paths:
        say("prefix_rule(")
        say(f'    pattern = ["python3", "{pth}"],')
        say('    decision = "allow",')
        say('    justification = "BlueMagpie-TTS runs on the Intel GPU, which the Codex sandbox hides",')
        say(")")
    return 0


# ---------------------------------------------------------------- main
def formats_arg(v: str) -> list[str]:
    return [x for x in v.split(",") if x in ("mp3", "ogg")]


def main() -> int:
    ap = argparse.ArgumentParser(prog="bluemagpie_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--device", choices=["auto", "xpu", "cpu", "cuda", "mps"], default="auto")
    s.add_argument("--whisper", action="store_true", help="also download Whisper for --verify")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--json", action="store_true")

    c = sub.add_parser("centroid", help="compute a speaker vector from recordings of one person")
    c.add_argument("--ref", action="append", required=True, help="recording (repeat for several clips of the same person)")
    c.add_argument("--out", required=True, help="where to save the .pt file (keep it private)")
    c.add_argument("--device", default="auto")
    c.add_argument("--dry-run", action="store_true")

    sub.add_parser("codex-rule", help="print a Codex rule so the Intel GPU works inside Codex")

    for kind in ("say", "clone"):
        g = sub.add_parser(kind, help="built-in voice" if kind == "say" else "clone a recording or speaker vector")
        g.add_argument("--text", help="the line to read (Traditional Chinese works as is)")
        g.add_argument("--text-file", help="file with one line per row")
        g.add_argument("--jobs", help='JSON file: [{"id": "npc-01", "text": "...", "cfg": 2.5, "steps": 25}]')
        if kind == "say":
            g.add_argument("--voice", choices=VOICES, default="female_voice", help="built-in voice")
        else:
            g.add_argument("--ref", action="append", help="reference recording (3 s or more, no transcript needed)")
            g.add_argument("--centroid", help="speaker vector .pt from the centroid subcommand")
            g.add_argument("--mix", help="blend a built-in voice into the speaker vector, e.g. hung_yi_lee:0.2")
        g.add_argument("--cfg", type=float, default=2.0, help="cfg_value (official range 2.0-2.8)")
        g.add_argument("--steps", type=int, default=10, help="inference_timesteps (more is slower)")
        g.add_argument("--device", default="auto", help="auto (cuda, xpu, mps, cpu), or one of them")
        g.add_argument("--fp32", action="store_true", help="float32 instead of the model's bfloat16")
        g.add_argument("--name", help="short name for files and the output folder")
        g.add_argument("--request", help="the user's original wording, saved in the manifest")
        g.add_argument("--n", type=int, default=1, help="takes per line (1-10)")
        g.add_argument("--seed", type=int, help="first seed; others count up from it (default: random)")
        g.add_argument("--out-dir", help=f"parent folder (default ./{OUT_DEFAULT})")
        g.add_argument("--formats", type=formats_arg, default=["mp3"], help="extra formats besides WAV: mp3, ogg")
        g.add_argument("--verify", action="store_true", help="transcribe each take with Whisper and compare")
        g.add_argument("--lang", default="zh", help="language code for --verify")
        g.add_argument("--aliases", help="TSV for --verify: word<TAB><TAB>spellings Whisper may use (Claude -> cloud)")
        g.add_argument("--dry-run", action="store_true", help="print what would be generated, write nothing")

    a = ap.parse_args()
    return {"doctor": cmd_doctor, "setup": cmd_setup, "centroid": cmd_centroid,
            "codex-rule": cmd_codex_rule}.get(a.cmd, cmd_generate)(a)


if __name__ == "__main__":
    sys.exit(main())
