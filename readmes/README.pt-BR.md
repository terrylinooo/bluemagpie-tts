# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Um skill não oficial para Claude Code e Codex que usa o BlueMagpie-TTS (藍鵲) da OpenFormosa. Gere na sua própria máquina fala em mandarim taiwanês, inclusive frases que misturam chinês e inglês.

## Artigos relacionados

- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## O que ele faz

- Lê texto com `female_voice` ou `hung_yi_lee`.
- Clona uma gravação autorizada sem transcrição e salva vetores de locutor reutilizáveis para mixagem.
- Depois do setup, gera offline frases avulsas ou lotes, em WAV e MP3 por padrão e OGG opcional.
- Confere as palavras faladas com o Whisper via `--verify`.

## Instalação

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Ou peça ao seu agente para instalar.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Para um único projeto, clone em `.claude/skills/bluemagpie-tts` (Claude Code) ou `.agents/skills/bluemagpie-tts` (Codex) dentro do projeto. Reinicie o agente se o skill não aparecer.

O setup requer Linux ou macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` e `ffmpeg`.

## Uso

Comece com `doctor`. Revise o plano do `setup` antes de aprovar a instalação.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (digite `$` ou escolha o skill com `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Ou só peça

Peça com suas próprias palavras.
```
Leia "這個 feature 明天上線" com sotaque taiwanês usando o BlueMagpie
Clone minha voz a partir de me.wav e diga "週末我帶著相機去海邊散步", 3 versões
Crie um vetor de locutor com meus três clipes e leia esta frase com o inglês bem pronunciado
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica, só em leitura, hardware, disco, ferramentas e o que está instalado |
| `setup` | Mostra o plano de instalação e instala depois que você concorda |
| `say` | Lê texto com uma voz embutida |
| `clone` | Lê texto com a voz da sua gravação ou vetor de locutor, opcionalmente mixada com uma voz embutida |
| `centroid` | Calcula um vetor de locutor a partir de um ou mais clipes da mesma pessoa |
| `codex-rule` | Imprime uma regra do Codex para a GPU Intel funcionar dentro do sandbox do Codex |

Abra o `index.html` na sua [pasta de saída](../references/voices.md#output) para ouvir as tomadas.

## Hardware

Roda em gráficos Intel (XPU), NVIDIA (CUDA), Apple Silicon (MPS) ou CPU. Veja [requisitos de dispositivo, espaço em disco e tempos](../references/hardware.md) e [configuração da GPU Intel no Codex](../references/troubleshooting.md#intel-gpu).

## O que ele não faz

- Gerar fala natural só em inglês ou reproduzir de forma consistente o locutor clonado. Veja a [precisão medida](../references/accuracy.md).
- Pronunciar inglês de forma confiável num clone direto a partir de uma referência em chinês. Use a [mixagem com vetor de locutor](../references/accuracy.md#mixed-chinese-english-lines).
- Fazer fine-tuning do modelo. Veja os [resultados do fine-tuning](../references/voices.md#fine-tuning).

## Licença

- O skill tem [licença MIT](../LICENSE). Pesos do modelo, gravações e vetores de locutor são obtidos à parte.
- O código e os pesos do BlueMagpie-TTS permitem uso comercial sob Apache-2.0. Veja as [licenças originais e permissões de voz](../references/license.md).

## Mais do autor

[Ferramentas de IA para desenvolvimento de jogos](https://terryl.in/pt/blog) em 15 idiomas.
