# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill Claude Code et Codex non officiel pour BlueMagpie-TTS (藍鵲) d'OpenFormosa. Générez sur votre propre machine de la parole en mandarin taïwanais, y compris des phrases qui mélangent chinois et anglais.

## Articles liés

- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Ce qu'il fait

- Lit le texte avec `female_voice` ou `hung_yi_lee`.
- Clone un enregistrement autorisé sans transcription et enregistre des vecteurs de locuteur réutilisables pour les mélanges.
- Génère hors ligne, après le setup, des phrases isolées ou des lots, en WAV et MP3 par défaut et en OGG en option.
- Vérifie les mots prononcés avec Whisper via `--verify`.

## Installation

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Ou demandez à votre agent de l'installer.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Pour un seul projet, clonez dans `.claude/skills/bluemagpie-tts` (Claude Code) ou `.agents/skills/bluemagpie-tts` (Codex) à l'intérieur du projet. Redémarrez l'agent si le skill n'apparaît pas.

Le setup nécessite Linux ou macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` et `ffmpeg`.

## Utilisation

Commencez par `doctor`. Relisez le plan de `setup` avant d'approuver l'installation.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (tapez `$` ou choisissez le skill avec `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Ou dites-le simplement

Demandez en langage courant.
```
Lis « 這個 feature 明天上線 » avec un accent taïwanais grâce à BlueMagpie
Clone ma voix à partir de me.wav et dis « 週末我帶著相機去海邊散步 », 3 versions
Crée un vecteur de locuteur à partir de mes trois extraits et lis cette phrase en prononçant bien l'anglais
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie en lecture seule le matériel, le disque, les outils et ce qui est installé |
| `setup` | Affiche le plan d'installation, puis installe après votre accord |
| `say` | Lit le texte avec une voix intégrée |
| `clone` | Lit le texte avec la voix de votre enregistrement ou de votre vecteur de locuteur, éventuellement mélangée à une voix intégrée |
| `centroid` | Calcule un vecteur de locuteur à partir d'un ou plusieurs extraits de la même personne |
| `codex-rule` | Affiche une règle Codex pour que le GPU Intel fonctionne dans le sandbox de Codex |

Ouvrez `index.html` dans votre [dossier de sortie](../references/voices.md#output) pour écouter les prises.

## Matériel

Fonctionne sur GPU Intel (XPU), NVIDIA (CUDA), Apple Silicon (MPS) ou CPU. Voir [configuration requise, espace disque et durées](../references/hardware.md) et [configuration du GPU Intel dans Codex](../references/troubleshooting.md#intel-gpu).

## Ce qu'il ne fait pas

- Produire une voix naturelle uniquement en anglais, ou reproduire de façon constante le locuteur cloné. Voir la [précision mesurée](../references/accuracy.md).
- Prononcer l'anglais de façon fiable lors d'un clonage direct à partir d'une référence en chinois. Utilisez le [mélange de vecteurs de locuteur](../references/accuracy.md#mixed-chinese-english-lines).
- Affiner (fine-tune) le modèle. Voir les [résultats du fine-tuning](../references/voices.md#fine-tuning).

## Licence

- Le skill est sous [licence MIT](../LICENSE). Les poids du modèle, les enregistrements et les vecteurs de locuteur sont fournis séparément.
- Le code et les poids de BlueMagpie-TTS autorisent l'usage commercial sous Apache-2.0. Voir les [licences en amont et les autorisations des voix](../references/license.md).

## Du même auteur

[Outils d'IA pour le développement de jeux](https://terryl.in/fr/blog), en 15 langues.
