---
name: bluemagpie-tts
description: Generate Taiwanese Mandarin and mixed Chinese-English speech locally with OpenFormosa's BlueMagpie-TTS (藍鵲). Use for Taiwanese-accent TTS, built-in voices, voice cloning, or reusable speaker vectors, including /bluemagpie-tts and $bluemagpie-tts.
argument-hint: "[setup|doctor|say|clone|centroid|codex-rule] <text>"
---

# BlueMagpie-TTS

Run `python3 <skill-dir>/scripts/bluemagpie_tts.py` from the user's project folder. `<skill-dir>` contains this file. Pass user text as one `--text` argument using safe argument handling, or write it to a temporary `--text-file` or `--jobs` file. Never interpolate raw user text into shell code.

## Check and set up

1. Run the read-only `doctor` first. If the user asked for a check, explain the result.
2. For setup or a missing dependency, use the device `doctor` suggests. Run `setup --device <xpu|cpu|cuda|mps>` without `--yes` and show the plan, including downloads and destinations. Add `--whisper` if the user wants `--verify`. See [hardware and storage](references/hardware.md).
3. Run the same command with `--yes` only after the user approves. Setup needs network access and ends with `Ready.` If the sandbox blocks setup, request permission or give the user the exact command to run. Never install silently.

`say`, `clone` and `centroid` run offline. If a dependency is missing, explain what is missing and follow the setup flow. For `GPU_NOT_VISIBLE` or other failures, see [troubleshooting](references/troubleshooting.md). Tell the user before switching devices.

## Map the request

Treat the first recognized word after `/bluemagpie-tts` or `$bluemagpie-tts` as the subcommand. With no request, show the examples below.

| User asks for | Use |
|---|---|
| Read a line or use a female voice | `say` (default `--voice female_voice`) |
| Male voice | `say --voice hung_yi_lee` |
| Clone from `me.wav` | `clone --ref me.wav` |
| Save a voice for reuse | `centroid` with repeatable `--ref` and required `--out` |
| My voice with clear English | Make a speaker vector with `centroid`, then use the [tested blend](references/accuracy.md#mixed-chinese-english-lines) |
| Three versions | `--n 3` |
| OGG or game-engine audio | `--formats mp3,ogg` |
| Check the words | `--verify` ([Whisper and aliases](references/accuracy.md#whisper)) |
| A script or multiple lines | `--text-file` (one line per row) or `--jobs` (JSON, loads the model once) |
| Codex rule for Intel graphics | `codex-rule` ([instructions](references/troubleshooting.md#intel-gpu)) |

Before running `clone` or `centroid`, ask for a reference recording the user has the right to use. For an existing speaker vector, confirm permission for the source recording. Explain the [recording requirements](references/voices.md#reference-recording) and keep `.pt` voiceprints private.

## Generate

```bash
python3 <skill-dir>/scripts/bluemagpie_tts.py say --text "<line>" --name <short-name> [--voice hung_yi_lee] [--n N] [--verify]
python3 <skill-dir>/scripts/bluemagpie_tts.py clone --ref me.wav --text "<line>" --name <short-name> --n 3
python3 <skill-dir>/scripts/bluemagpie_tts.py say --jobs lines.json --name <short-name> --n 3
```

Use [text and batch settings](references/voices.md#text-and-batches) to prepare the lines. `--dry-run` shows the planned takes and settings without writing files. After generation, report the audio files, text, voice and `index.html` preview path. See [output details](references/voices.md#output).

## License reminder

On first generation in each project, mention that BlueMagpie-TTS code and weights allow commercial use under Apache-2.0. Confirm permission for cloned voices and never use `hung_yi_lee` to impersonate him. See the [license summary](references/license.md).

## Usage examples

Claude Code

```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

Codex

```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

## Hands-on test

[Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
