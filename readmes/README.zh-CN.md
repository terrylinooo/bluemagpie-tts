# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 和 Codex skill，对应 OpenFormosa 的 BlueMagpie-TTS（蓝鹊）。在自己的电脑上生成台湾口音的普通话语音，中英混杂的句子也能读。

## 相关文章

- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 功能

- 用 `female_voice` 或 `hung_yi_lee` 朗读文本。
- 无需文字稿即可克隆经授权的录音，并保存可复用、可混合的说话人向量。
- 安装完成后离线生成单句或批量内容，默认输出 WAV 和 MP3，也可选 OGG。
- 加上 `--verify` 用 Whisper 检查读出的字词。

## 安装

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

或者让 agent 帮你安装。
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

只装在单个项目里的话，clone 到项目中的 `.claude/skills/bluemagpie-tts`（Claude Code）或 `.agents/skills/bluemagpie-tts`（Codex）。skill 没出现就重启 agent。

安装需要 Linux 或 macOS（Apple Silicon）、Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/)、`curl` 和 `ffmpeg`。

## 用法

先运行 `doctor`。看过 `setup` 的计划再同意安装。

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex（输入 `$` 或用 `/skills` 选择 skill）
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### 或者直接说

用平常的话说就行。
```
用 BlueMagpie 以台湾口音读“這個 feature 明天上線”
用 me.wav 克隆我的声音，读“週末我帶著相機去海邊散步”，3 个版本
用我的三段录音做一个说话人向量，把这句话读出来，英文要读对
```

| 子命令 | 功能 |
|---|---|
| `doctor` | 只读检查硬件、磁盘、工具和已安装的内容 |
| `setup` | 列出安装计划，你同意后再安装 |
| `say` | 用内置音色朗读文本 |
| `clone` | 用你的录音或说话人向量的声音朗读，可选与内置音色混合 |
| `centroid` | 从同一个人的一段或多段录音计算说话人向量 |
| `codex-rule` | 输出一条 Codex 规则，让 Intel GPU 能在 Codex 沙箱内工作 |

打开[输出文件夹](../references/voices.md#output)里的 `index.html` 试听各个版本。

## 硬件

可在 Intel 显卡（XPU）、NVIDIA（CUDA）、Apple Silicon（MPS）或 CPU 上运行。详见[设备要求、磁盘空间和耗时](../references/hardware.md)以及[在 Codex 中配置 Intel GPU](../references/troubleshooting.md#intel-gpu)。

## 做不到的事

- 生成自然的纯英文语音，或稳定地贴近被克隆的说话人。详见[实测准确度](../references/accuracy.md)。
- 用中文参考录音直接克隆时，稳定地读对英文。请改用[说话人向量混合](../references/accuracy.md#mixed-chinese-english-lines)。
- 微调模型。详见[微调结果](../references/voices.md#fine-tuning)。

## 许可证

- 本 skill 采用 [MIT 许可证](../LICENSE)。模型权重、录音和说话人向量需另行提供。
- BlueMagpie-TTS 的代码和权重采用 Apache-2.0，允许商用。详见[上游许可证与音色使用许可](../references/license.md)。

## 作者的更多作品

[游戏开发 AI 工具](https://terryl.in/zh-cn/blog)，提供 15 种语言。
