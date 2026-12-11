# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill no oficial para Claude Code y Codex que usa BlueMagpie-TTS (藍鵲) de OpenFormosa. Genera en tu propia máquina voz en mandarín taiwanés, incluso con frases que mezclan chino e inglés.

## Artículos relacionados

- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Qué hace

- Lee texto con `female_voice` o `hung_yi_lee`.
- Clona una grabación autorizada sin transcripción y guarda vectores de hablante reutilizables para mezclarlos.
- Tras el setup, genera sin conexión frases sueltas o lotes, en WAV y MP3 por defecto y en OGG de forma opcional.
- Comprueba las palabras pronunciadas con Whisper mediante `--verify`.

## Instalación

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

O pídele a tu agente que lo instale.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Para un solo proyecto, clona en `.claude/skills/bluemagpie-tts` (Claude Code) o `.agents/skills/bluemagpie-tts` (Codex) dentro del proyecto. Reinicia el agente si el skill no aparece.

El setup requiere Linux o macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` y `ffmpeg`.

## Uso

Empieza con `doctor`. Revisa el plan de `setup` antes de aprobar la instalación.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (escribe `$` o elige el skill con `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### O simplemente pídelo

Pídelo con tus propias palabras.
```
Lee «這個 feature 明天上線» con acento taiwanés usando BlueMagpie
Clona mi voz a partir de me.wav y di «週末我帶著相機去海邊散步», 3 versiones
Crea un vector de hablante con mis tres clips y lee esta frase pronunciando bien el inglés
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa en modo solo lectura el hardware, el disco, las herramientas y lo instalado |
| `setup` | Muestra el plan de instalación e instala cuando lo apruebas |
| `say` | Lee texto con una voz integrada |
| `clone` | Lee texto con la voz de tu grabación o vector de hablante, opcionalmente mezclada con una voz integrada |
| `centroid` | Calcula un vector de hablante a partir de uno o más clips de la misma persona |
| `codex-rule` | Imprime una regla de Codex para que la GPU Intel funcione dentro del sandbox de Codex |

Abre `index.html` en tu [carpeta de salida](../references/voices.md#output) para escuchar las tomas.

## Hardware

Funciona con gráficos Intel (XPU), NVIDIA (CUDA), Apple Silicon (MPS) o CPU. Consulta [requisitos del dispositivo, espacio en disco y tiempos](../references/hardware.md) y [configuración de la GPU Intel en Codex](../references/troubleshooting.md#intel-gpu).

## Qué no puede hacer

- Producir voz natural solo en inglés ni imitar de forma constante al hablante clonado. Consulta la [precisión medida](../references/accuracy.md).
- Pronunciar bien el inglés de forma fiable en un clon directo a partir de una referencia en chino. Usa la [mezcla con vector de hablante](../references/accuracy.md#mixed-chinese-english-lines).
- Hacer fine-tuning del modelo. Consulta los [resultados del fine-tuning](../references/voices.md#fine-tuning).

## Licencia

- El skill tiene [licencia MIT](../LICENSE). Los pesos del modelo, las grabaciones y los vectores de hablante se obtienen por separado.
- El código y los pesos de BlueMagpie-TTS permiten uso comercial bajo Apache-2.0. Consulta las [licencias originales y los permisos de voz](../references/license.md).

## Más del autor

[Herramientas de IA para desarrollo de videojuegos](https://terryl.in/es/blog) en 15 idiomas.
