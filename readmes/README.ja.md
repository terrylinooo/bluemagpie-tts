# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

OpenFormosa の BlueMagpie-TTS（藍鵲）を使う、非公式の Claude Code / Codex 用 skill です。中国語と英語が混ざった文も、台湾華語の音声として手元のマシンで生成できます。

## 関連記事

- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## できること

- `female_voice` または `hung_yi_lee` でテキストを読み上げます。
- 書き起こしなしで許可済みの録音をクローンし、ブレンド用に再利用できる話者ベクトルを保存します。
- セットアップ後はオフラインで 1 文ずつでもバッチでも生成でき、デフォルトで WAV と MP3、必要なら OGG も出力します。
- `--verify` で Whisper を使い、読み上げた語を確認します。

## インストール

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

エージェントにインストールを頼むこともできます。
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

特定のプロジェクトだけで使う場合は、プロジェクト内の `.claude/skills/bluemagpie-tts`（Claude Code）または `.agents/skills/bluemagpie-tts`（Codex）に clone します。skill が表示されなければエージェントを再起動してください。

セットアップには Linux または macOS（Apple Silicon）、Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/)、`curl`、`ffmpeg` が必要です。

## 使い方

まず `doctor` を実行します。`setup` の計画を確認してからインストールを承認してください。

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex（`$` を入力するか `/skills` で skill を選択）
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### 自然な言葉で頼む

普段の言葉で頼めます。
```
BlueMagpie で「這個 feature 明天上線」を台湾訛りで読んで
me.wav から私の声をクローンして「週末我帶著相機去海邊散步」を読んで、3 テイク
私の 3 つの録音から話者ベクトルを作って、英語を正しく発音してこの文を読んで
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | ハードウェア、ディスク、ツール、インストール状況を読み取り専用で確認 |
| `setup` | インストール計画を表示し、同意後にインストール |
| `say` | 内蔵ボイスでテキストを読み上げ |
| `clone` | あなたの録音または話者ベクトルの声で読み上げ。内蔵ボイスとのブレンドも可能 |
| `centroid` | 同じ人物の 1 つ以上の録音から話者ベクトルを計算 |
| `codex-rule` | Codex のサンドボックス内で Intel GPU を使えるようにする Codex ルールを出力 |

[出力フォルダー](../references/voices.md#output)の `index.html` を開くとテイクを試聴できます。

## ハードウェア

Intel グラフィックス（XPU）、NVIDIA（CUDA）、Apple Silicon（MPS）、CPU で動作します。[デバイス要件、ディスク容量、処理時間](../references/hardware.md)と [Codex での Intel GPU 設定](../references/troubleshooting.md#intel-gpu)を参照してください。

## できないこと

- 自然な英語だけの音声の生成や、クローン元の話者への安定した一致。[実測した精度](../references/accuracy.md)を参照してください。
- 中国語の参照録音から直接クローンしたときの、英語の安定した発音。[話者ベクトルのブレンド](../references/accuracy.md#mixed-chinese-english-lines)を使ってください。
- モデルのファインチューニング。[ファインチューニングの結果](../references/voices.md#fine-tuning)を参照してください。

## ライセンス

- この skill は [MIT ライセンス](../LICENSE)です。モデルの重み、録音、話者ベクトルは別途用意します。
- BlueMagpie-TTS のコードと重みは Apache-2.0 で、商用利用できます。[上流のライセンスとボイスの利用許可](../references/license.md)を参照してください。

## 作者のその他の記事

[ゲーム開発のための AI ツール](https://terryl.in/ja/blog)（15 言語）
