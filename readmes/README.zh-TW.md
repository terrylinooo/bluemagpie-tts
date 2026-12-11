# bluemagpie-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，對應 OpenFormosa 的 BlueMagpie-TTS（藍鵲）。在自己的電腦上生成台灣口音的中文語音，中英夾雜的句子也能念。

## 相關文章

- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 功能

- 用 `female_voice` 或 `hung_yi_lee` 朗讀文字。
- 不需逐字稿就能複製經授權的錄音，並儲存可重複使用、可混合的說話者向量。
- 安裝完成後離線生成單句或批次，預設輸出 WAV 和 MP3，也可選 OGG。
- 加上 `--verify` 用 Whisper 檢查念出的字。

## 安裝

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

或請 agent 幫你安裝。
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

只裝在單一專案的話，clone 到專案裡的 `.claude/skills/bluemagpie-tts`（Claude Code）或 `.agents/skills/bluemagpie-tts`（Codex）。skill 沒出現就重新啟動 agent。

安裝需要 Linux 或 macOS（Apple Silicon）、Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/)、`curl` 和 `ffmpeg`。

## 使用方式

先執行 `doctor`。看過 `setup` 的計畫再同意安裝。

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex（輸入 `$` 或用 `/skills` 選擇 skill）
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### 或直接用說的

用一般的話交代就行。
```
用 BlueMagpie 以台灣口音念「這個 feature 明天上線」
用 me.wav 複製我的聲音，念「週末我帶著相機去海邊散步」，3 個版本
用我的三段錄音做一個說話者向量，把這句念出來，英文要念對
```

| 子指令 | 功能 |
|---|---|
| `doctor` | 唯讀檢查硬體、磁碟、工具和已安裝的項目 |
| `setup` | 列出安裝計畫，你同意後才安裝 |
| `say` | 用內建音色朗讀文字 |
| `clone` | 用你的錄音或說話者向量的聲音朗讀，可選擇與內建音色混合 |
| `centroid` | 從同一個人的一段或多段錄音算出說話者向量 |
| `codex-rule` | 印出一條 Codex 規則，讓 Intel GPU 能在 Codex 沙箱內運作 |

打開[輸出資料夾](../references/voices.md#output)裡的 `index.html` 試聽各個版本。

## 硬體

可在 Intel 顯示晶片（XPU）、NVIDIA（CUDA）、Apple Silicon（MPS）或 CPU 上執行。詳見[裝置需求、磁碟空間和耗時](../references/hardware.md)與[在 Codex 中設定 Intel GPU](../references/troubleshooting.md#intel-gpu)。

## 做不到的事

- 生成自然的純英文語音，或穩定地貼近被複製的說話者。詳見[實測準確度](../references/accuracy.md)。
- 用中文參考錄音直接複製時，穩定念對英文。請改用[說話者向量混合](../references/accuracy.md#mixed-chinese-english-lines)。
- 微調模型。詳見[微調結果](../references/voices.md#fine-tuning)。

## 授權

- 這個 skill 採 [MIT 授權](../LICENSE)。模型權重、錄音和說話者向量都另外提供。
- BlueMagpie-TTS 的程式碼和權重採 Apache-2.0，可商用。詳見[上游授權與音色使用許可](../references/license.md)。

## 作者的其他作品

[遊戲開發用的 AI 工具](https://terryl.in/zh-tw/blog)，提供 15 種語言。
