# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

OpenFormosa의 BlueMagpie-TTS(藍鵲)용 비공식 Claude Code·Codex skill입니다. 중국어와 영어가 섞인 문장도 대만식 중국어 음성으로 내 컴퓨터에서 생성합니다.

## 관련 글

- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 기능

- `female_voice` 또는 `hung_yi_lee`로 텍스트를 읽습니다.
- 받아쓰기 없이 허락받은 녹음을 클론하고, 블렌딩에 다시 쓸 수 있는 화자 벡터를 저장합니다.
- 설정 후 오프라인으로 한 문장 또는 일괄 생성하며, 기본으로 WAV와 MP3를, 선택적으로 OGG를 만듭니다.
- `--verify`로 Whisper를 써서 읽은 단어를 확인합니다.

## 설치

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

에이전트에게 설치를 맡길 수도 있습니다.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

한 프로젝트에서만 쓰려면 프로젝트 안의 `.claude/skills/bluemagpie-tts`(Claude Code) 또는 `.agents/skills/bluemagpie-tts`(Codex)에 clone하세요. skill이 보이지 않으면 에이전트를 다시 시작하세요.

설정에는 Linux 또는 macOS(Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl`, `ffmpeg`가 필요합니다.

## 사용법

먼저 `doctor`를 실행하세요. `setup` 계획을 검토한 뒤 설치를 승인하세요.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex(`$`를 입력하거나 `/skills`에서 skill 선택)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### 그냥 말로 요청하기

평소 말투로 요청하면 됩니다.
```
BlueMagpie로 「這個 feature 明天上線」을 대만 억양으로 읽어 줘
me.wav로 내 목소리를 클론해서 「週末我帶著相機去海邊散步」를 읽어 줘, 3개 버전
내 녹음 세 개로 화자 벡터를 만들고 영어 발음을 제대로 해서 이 문장을 읽어 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 하드웨어, 디스크, 도구, 설치 상태를 읽기 전용으로 점검 |
| `setup` | 설치 계획을 보여 주고 동의하면 설치 |
| `say` | 내장 음성으로 텍스트 읽기 |
| `clone` | 내 녹음이나 화자 벡터의 목소리로 읽기. 내장 음성과 블렌딩도 가능 |
| `centroid` | 같은 사람의 녹음 하나 이상으로 화자 벡터 계산 |
| `codex-rule` | Codex 샌드박스 안에서 Intel GPU가 작동하도록 Codex 규칙 출력 |

[출력 폴더](../references/voices.md#output)의 `index.html`을 열어 테이크를 들어 보세요.

## 하드웨어

Intel 그래픽(XPU), NVIDIA(CUDA), Apple Silicon(MPS), CPU에서 실행됩니다. [장치 요구 사항, 디스크 공간, 소요 시간](../references/hardware.md)과 [Codex에서 Intel GPU 설정](../references/troubleshooting.md#intel-gpu)을 참고하세요.

## 할 수 없는 것

- 자연스러운 영어 전용 음성 생성이나 클론한 화자와의 일관된 일치. [실측 정확도](../references/accuracy.md)를 참고하세요.
- 중국어 참조 녹음으로 직접 클론할 때 영어를 안정적으로 발음하기. [화자 벡터 블렌딩](../references/accuracy.md#mixed-chinese-english-lines)을 쓰세요.
- 모델 파인튜닝. [파인튜닝 결과](../references/voices.md#fine-tuning)를 참고하세요.

## 라이선스

- 이 skill은 [MIT 라이선스](../LICENSE)입니다. 모델 가중치, 녹음, 화자 벡터는 별도로 제공됩니다.
- BlueMagpie-TTS 코드와 가중치는 Apache-2.0으로 상업적 사용이 가능합니다. [업스트림 라이선스와 음성 사용 허가](../references/license.md)를 참고하세요.

## 작성자의 다른 글

[게임 개발을 위한 AI 도구](https://terryl.in/ko/blog), 15개 언어로 제공.
