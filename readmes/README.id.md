# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill Claude Code dan Codex tidak resmi untuk BlueMagpie-TTS (藍鵲) dari OpenFormosa. Hasilkan suara Mandarin Taiwan di mesinmu sendiri, termasuk kalimat campuran Mandarin dan Inggris.

## Artikel terkait

- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Fungsinya

- Membacakan teks dengan `female_voice` atau `hung_yi_lee`.
- Mengklon rekaman yang diizinkan tanpa transkrip dan menyimpan vektor pembicara yang bisa dipakai ulang untuk blending.
- Setelah setup, menghasilkan kalimat tunggal atau batch secara offline, dalam WAV dan MP3 secara default serta OGG opsional.
- Memeriksa kata yang diucapkan dengan Whisper lewat `--verify`.

## Instalasi

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Atau minta agent untuk memasangnya.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Untuk satu proyek saja, clone ke `.claude/skills/bluemagpie-tts` (Claude Code) atau `.agents/skills/bluemagpie-tts` (Codex) di dalam proyek. Mulai ulang agent jika skill tidak muncul.

Setup membutuhkan Linux atau macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl`, dan `ffmpeg`.

## Penggunaan

Mulai dengan `doctor`. Tinjau rencana `setup` sebelum menyetujui instalasi.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (ketik `$` atau pilih skill lewat `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Atau cukup minta langsung

Minta dengan bahasa sehari-hari.
```
Bacakan 「這個 feature 明天上線」 dengan aksen Taiwan memakai BlueMagpie
Klon suaraku dari me.wav lalu ucapkan 「週末我帶著相機去海邊散步」, 3 versi
Buat vektor pembicara dari tiga klipku dan bacakan kalimat ini dengan pelafalan bahasa Inggris yang benar
```

| Subperintah | Fungsi |
|---|---|
| `doctor` | Pemeriksaan baca-saja atas perangkat keras, disk, tools, dan yang sudah terpasang |
| `setup` | Menampilkan rencana instalasi, lalu memasang setelah kamu setuju |
| `say` | Membacakan teks dengan suara bawaan |
| `clone` | Membacakan teks dengan suara dari rekamanmu atau vektor pembicara, opsional dicampur dengan suara bawaan |
| `centroid` | Menghitung vektor pembicara dari satu atau beberapa klip orang yang sama |
| `codex-rule` | Mencetak aturan Codex agar GPU Intel berjalan di dalam sandbox Codex |

Buka `index.html` di [folder output](../references/voices.md#output) untuk mendengarkan take.

## Perangkat keras

Berjalan di grafis Intel (XPU), NVIDIA (CUDA), Apple Silicon (MPS), atau CPU. Lihat [kebutuhan perangkat, ruang disk, dan waktu proses](../references/hardware.md) serta [penyiapan GPU Intel di Codex](../references/troubleshooting.md#intel-gpu).

## Yang tidak bisa dilakukan

- Menghasilkan suara bahasa Inggris saja yang alami, atau menyamai pembicara yang diklon secara konsisten. Lihat [akurasi terukur](../references/accuracy.md).
- Melafalkan bahasa Inggris dengan andal pada klon langsung dari referensi berbahasa Mandarin. Gunakan [blending vektor pembicara](../references/accuracy.md#mixed-chinese-english-lines).
- Melakukan fine-tune pada model. Lihat [hasil fine-tuning](../references/voices.md#fine-tuning).

## Lisensi

- Skill ini berlisensi [MIT](../LICENSE). Bobot model, rekaman, dan vektor pembicara disediakan terpisah.
- Kode dan bobot BlueMagpie-TTS mengizinkan penggunaan komersial di bawah Apache-2.0. Lihat [lisensi upstream dan izin suara](../references/license.md).

## Lainnya dari penulis

[Tools AI untuk pengembangan game](https://terryl.in/id/blog) dalam 15 bahasa.
