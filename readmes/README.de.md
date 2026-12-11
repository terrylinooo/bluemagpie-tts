# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Claude-Code- und Codex-Skill für BlueMagpie-TTS (藍鵲) von OpenFormosa. Erzeuge auf deinem eigenen Rechner Sprache in taiwanischem Mandarin, auch für Sätze, die Chinesisch und Englisch mischen.

## Verwandte Artikel

- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Was er kann

- Liest Text mit `female_voice` oder `hung_yi_lee`.
- Klont eine freigegebene Aufnahme ohne Transkript und speichert wiederverwendbare Sprechervektoren zum Mischen.
- Erzeugt nach dem Setup offline einzelne Sätze oder Batches, standardmäßig als WAV und MP3, optional als OGG.
- Prüft die gesprochenen Wörter mit Whisper über `--verify`.

## Installation

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Oder überlass die Installation deinem Agenten.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Für nur ein Projekt klone in `.claude/skills/bluemagpie-tts` (Claude Code) oder `.agents/skills/bluemagpie-tts` (Codex) im Projekt. Starte den Agenten neu, falls der Skill nicht erscheint.

Das Setup benötigt Linux oder macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` und `ffmpeg`.

## Verwendung

Beginne mit `doctor`. Prüfe den Plan von `setup`, bevor du die Installation freigibst.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (`$` eingeben oder den Skill mit `/skills` auswählen)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Oder sag es einfach

Frag in normaler Sprache.
```
Lies „這個 feature 明天上線“ mit taiwanischem Akzent mit BlueMagpie
Klone meine Stimme aus me.wav und sag „週末我帶著相機去海邊散步“, 3 Versionen
Erstelle aus meinen drei Clips einen Sprechervektor und lies diesen Satz mit korrekt ausgesprochenem Englisch
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft schreibgeschützt Hardware, Speicherplatz, Tools und Installiertes |
| `setup` | Zeigt den Installationsplan und installiert nach deiner Zustimmung |
| `say` | Liest Text mit einer eingebauten Stimme |
| `clone` | Liest Text mit der Stimme deiner Aufnahme oder deines Sprechervektors, optional gemischt mit einer eingebauten Stimme |
| `centroid` | Berechnet einen Sprechervektor aus einem oder mehreren Clips derselben Person |
| `codex-rule` | Gibt eine Codex-Regel aus, damit die Intel-GPU in der Codex-Sandbox funktioniert |

Öffne `index.html` in deinem [Ausgabeordner](../references/voices.md#output), um die Takes anzuhören.

## Hardware

Läuft auf Intel-Grafik (XPU), NVIDIA (CUDA), Apple Silicon (MPS) oder CPU. Siehe [Geräteanforderungen, Speicherplatz und Laufzeiten](../references/hardware.md) und [Intel-GPU-Einrichtung in Codex](../references/troubleshooting.md#intel-gpu).

## Was er nicht kann

- Natürliche rein englische Sprache erzeugen oder den geklonten Sprecher durchgehend treffen. Siehe [gemessene Genauigkeit](../references/accuracy.md).
- Englisch zuverlässig aussprechen, wenn direkt aus einer chinesischen Referenz geklont wird. Nutze die [Sprechervektor-Mischung](../references/accuracy.md#mixed-chinese-english-lines).
- Das Modell feinabstimmen. Siehe [Ergebnisse des Fine-Tunings](../references/voices.md#fine-tuning).

## Lizenz

- Der Skill steht unter der [MIT-Lizenz](../LICENSE). Modellgewichte, Aufnahmen und Sprechervektoren werden separat bereitgestellt.
- Code und Gewichte von BlueMagpie-TTS erlauben kommerzielle Nutzung unter Apache-2.0. Siehe [Upstream-Lizenzen und Stimmfreigaben](../references/license.md).

## Mehr vom Autor

[KI-Tools für die Spieleentwicklung](https://terryl.in/de/blog) in 15 Sprachen.
