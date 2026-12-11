# bluemagpie-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial Claude Code and Codex skill for OpenFormosa's BlueMagpie-TTS (藍鵲). Generate Taiwanese Mandarin speech with mixed Chinese-English lines on your own machine.

## Hands-on tests

- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## What it does

- Reads text with `female_voice` or `hung_yi_lee`.
- Clones a permitted recording without a transcript and saves reusable speaker vectors for blending.
- Generates single lines or batches offline after setup, with WAV and MP3 by default and optional OGG.
- Checks spoken words with Whisper via `--verify`.

## Install

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Or ask your agent to install it.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

For one project only, clone into `.claude/skills/bluemagpie-tts` (Claude Code) or `.agents/skills/bluemagpie-tts` (Codex) inside the project. Restart the agent if the skill does not show up.

Setup requires Linux or macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` and `ffmpeg`.

## Use

Start with `doctor`. Review the `setup` plan before approving installation.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (type `$` or pick the skill with `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Or just say it

Ask in plain language.
```
Read 「這個 feature 明天上線」 in a Taiwanese accent with BlueMagpie
Clone my voice from me.wav and say 「週末我帶著相機去海邊散步」, 3 versions
Make a speaker vector from my three clips and read this line with the English right
```

| Subcommand | What it does |
|---|---|
| `doctor` | Read-only check of hardware, disk, tools and what is installed |
| `setup` | Shows the install plan, then installs after you agree |
| `say` | Reads text with a built-in voice |
| `clone` | Reads text in the voice of your recording or speaker vector, optionally blended with a built-in voice |
| `centroid` | Computes a speaker vector from one or more clips of the same person |
| `codex-rule` | Prints a Codex rule so the Intel GPU works inside Codex's sandbox |

Open `index.html` in your [output folder](references/voices.md#output) to listen to the takes.

## Hardware

Runs on Intel graphics (XPU), NVIDIA (CUDA), Apple Silicon (MPS) or CPU. See [device requirements, disk space and timings](references/hardware.md) and [Intel GPU setup in Codex](references/troubleshooting.md#intel-gpu).

## What it cannot do

- Produce natural English-only speech or consistently match a cloned speaker. See [measured accuracy](references/accuracy.md).
- Reliably pronounce English in a direct clone from a Chinese reference. Use the [speaker-vector blend](references/accuracy.md#mixed-chinese-english-lines).
- Fine-tune the model. See [fine-tuning results](references/voices.md#fine-tuning).

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

- The skill is [MIT-licensed](LICENSE). Model weights, recordings and speaker vectors are supplied separately.
- BlueMagpie-TTS code and weights allow commercial use under Apache-2.0. See the [upstream licenses and voice permissions](references/license.md).

## More from the author

[AI tools for game development](https://terryl.in/en/blog) in 15 languages.
