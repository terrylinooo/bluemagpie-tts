# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex для BlueMagpie-TTS (藍鵲) от OpenFormosa. Синтезирует на вашем компьютере речь на тайваньском мандаринском, в том числе фразы со смесью китайского и английского.

## Статьи по теме

- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Что он делает

- Читает текст голосом `female_voice` или `hung_yi_lee`.
- Клонирует разрешённую запись без расшифровки и сохраняет векторы диктора для повторного использования и смешивания.
- После setup генерирует офлайн отдельные фразы или пакеты; по умолчанию WAV и MP3, по желанию OGG.
- Проверяет произнесённые слова через Whisper с флагом `--verify`.

## Установка

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Или попросите агента установить его.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Для одного проекта клонируйте в `.claude/skills/bluemagpie-tts` (Claude Code) или `.agents/skills/bluemagpie-tts` (Codex) внутри проекта. Если skill не появился, перезапустите агента.

Для setup нужны Linux или macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` и `ffmpeg`.

## Использование

Начните с `doctor`. Изучите план `setup`, прежде чем подтвердить установку.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (введите `$` или выберите skill через `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Или просто скажите

Просите обычными словами.
```
Прочитай «這個 feature 明天上線» с тайваньским акцентом через BlueMagpie
Клонируй мой голос из me.wav и скажи «週末我帶著相機去海邊散步», 3 версии
Сделай вектор диктора из трёх моих записей и прочитай эту фразу с правильным английским
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверка оборудования, диска, инструментов и установленного без изменений в системе |
| `setup` | Показывает план установки и устанавливает после вашего согласия |
| `say` | Читает текст встроенным голосом |
| `clone` | Читает текст голосом вашей записи или вектора диктора, при желании смешанным со встроенным голосом |
| `centroid` | Вычисляет вектор диктора по одной или нескольким записям одного человека |
| `codex-rule` | Выводит правило Codex, чтобы Intel GPU работал в песочнице Codex |

Откройте `index.html` в [папке вывода](../references/voices.md#output), чтобы прослушать дубли.

## Оборудование

Работает на графике Intel (XPU), NVIDIA (CUDA), Apple Silicon (MPS) или CPU. См. [требования к устройству, место на диске и время работы](../references/hardware.md) и [настройку Intel GPU в Codex](../references/troubleshooting.md#intel-gpu).

## Чего он не умеет

- Создавать естественную речь только на английском или стабильно повторять клонированного диктора. См. [измеренную точность](../references/accuracy.md).
- Надёжно произносить английский при прямом клонировании с китайской записи. Используйте [смешивание с вектором диктора](../references/accuracy.md#mixed-chinese-english-lines).
- Дообучать модель. См. [результаты дообучения](../references/voices.md#fine-tuning).

## Лицензия

- Skill распространяется по [лицензии MIT](../LICENSE). Веса модели, записи и векторы диктора поставляются отдельно.
- Код и веса BlueMagpie-TTS разрешают коммерческое использование по Apache-2.0. См. [лицензии upstream и разрешения на голоса](../references/license.md).

## Ещё от автора

[ИИ-инструменты для разработки игр](https://terryl.in/ru/blog) на 15 языках.
