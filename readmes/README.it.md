# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Uno skill non ufficiale per Claude Code e Codex che usa BlueMagpie-TTS (藍鵲) di OpenFormosa. Genera sulla tua macchina parlato in mandarino taiwanese, anche con frasi che mescolano cinese e inglese.

## Articoli correlati

- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Cosa fa

- Legge il testo con `female_voice` o `hung_yi_lee`.
- Clona una registrazione autorizzata senza trascrizione e salva vettori del parlante riutilizzabili per il blending.
- Dopo il setup genera offline frasi singole o batch, in WAV e MP3 per impostazione predefinita e in OGG a scelta.
- Controlla le parole pronunciate con Whisper tramite `--verify`.

## Installazione

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Oppure chiedi al tuo agente di installarlo.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Per un solo progetto, clona in `.claude/skills/bluemagpie-tts` (Claude Code) o `.agents/skills/bluemagpie-tts` (Codex) dentro il progetto. Riavvia l'agente se lo skill non compare.

Il setup richiede Linux o macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` e `ffmpeg`.

## Uso

Parti da `doctor`. Controlla il piano di `setup` prima di approvare l'installazione.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (digita `$` o scegli lo skill con `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Oppure chiedilo a parole

Chiedi con parole tue.
```
Leggi «這個 feature 明天上線» con accento taiwanese usando BlueMagpie
Clona la mia voce da me.wav e di' «週末我帶著相機去海邊散步», 3 versioni
Crea un vettore del parlante dalle mie tre clip e leggi questa frase pronunciando bene l'inglese
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controllo in sola lettura di hardware, disco, strumenti e componenti installati |
| `setup` | Mostra il piano di installazione, poi installa dopo il tuo consenso |
| `say` | Legge il testo con una voce integrata |
| `clone` | Legge il testo con la voce della tua registrazione o del tuo vettore del parlante, eventualmente miscelata con una voce integrata |
| `centroid` | Calcola un vettore del parlante da una o più clip della stessa persona |
| `codex-rule` | Stampa una regola Codex perché la GPU Intel funzioni nella sandbox di Codex |

Apri `index.html` nella tua [cartella di output](../references/voices.md#output) per ascoltare i take.

## Hardware

Funziona su grafica Intel (XPU), NVIDIA (CUDA), Apple Silicon (MPS) o CPU. Vedi [requisiti del dispositivo, spazio su disco e tempi](../references/hardware.md) e [configurazione della GPU Intel in Codex](../references/troubleshooting.md#intel-gpu).

## Cosa non può fare

- Produrre parlato naturale solo in inglese o somigliare in modo costante al parlante clonato. Vedi l'[accuratezza misurata](../references/accuracy.md).
- Pronunciare l'inglese in modo affidabile in un clone diretto da un riferimento in cinese. Usa il [blending con vettore del parlante](../references/accuracy.md#mixed-chinese-english-lines).
- Fare fine-tuning del modello. Vedi i [risultati del fine-tuning](../references/voices.md#fine-tuning).

## Licenza

- Lo skill è distribuito con [licenza MIT](../LICENSE). Pesi del modello, registrazioni e vettori del parlante si procurano a parte.
- Codice e pesi di BlueMagpie-TTS consentono l'uso commerciale sotto Apache-2.0. Vedi le [licenze upstream e i permessi sulle voci](../references/license.md).

## Altro dall'autore

[Strumenti di IA per lo sviluppo di videogiochi](https://terryl.in/it/blog) in 15 lingue.
