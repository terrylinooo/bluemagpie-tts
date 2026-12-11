# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

OpenFormosa'nın BlueMagpie-TTS (藍鵲) modeli için resmi olmayan bir Claude Code ve Codex skill'i. Çince ve İngilizcenin karıştığı cümleler dahil, Tayvan Mandarincesi konuşmayı kendi makinende üret.

## İlgili yazılar

- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Neler yapar

- Metni `female_voice` veya `hung_yi_lee` ile okur.
- İzin verilen bir kaydı transkript olmadan klonlar ve karıştırmak için tekrar kullanılabilir konuşmacı vektörleri kaydeder.
- Kurulumdan sonra tek cümleleri veya toplu işleri çevrimdışı üretir; varsayılan olarak WAV ve MP3, isteğe bağlı olarak OGG.
- `--verify` ile söylenen kelimeleri Whisper kullanarak kontrol eder.

## Kurulum

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Ya da kurulumu ajanından iste.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Yalnızca bir proje için proje içindeki `.claude/skills/bluemagpie-tts` (Claude Code) veya `.agents/skills/bluemagpie-tts` (Codex) klasörüne clone et. Skill görünmezse ajanı yeniden başlat.

Kurulum için Linux veya macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` ve `ffmpeg` gerekir.

## Kullanım

`doctor` ile başla. Kuruluma onay vermeden önce `setup` planını incele.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (`$` yaz ya da skill'i `/skills` ile seç)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Ya da düz cümleyle iste

Gündelik dille iste.
```
BlueMagpie ile 「這個 feature 明天上線」 cümlesini Tayvan aksanıyla oku
Sesimi me.wav'dan klonla ve 「週末我帶著相機去海邊散步」 de, 3 versiyon
Üç kaydımdan bir konuşmacı vektörü oluştur ve bu cümleyi İngilizcesini doğru telaffuz ederek oku
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Donanımı, diski, araçları ve kurulu olanları salt okunur şekilde kontrol eder |
| `setup` | Kurulum planını gösterir, onay verdikten sonra kurar |
| `say` | Metni yerleşik bir sesle okur |
| `clone` | Metni kaydının veya konuşmacı vektörünün sesiyle okur; isteğe bağlı olarak yerleşik bir sesle karıştırır |
| `centroid` | Aynı kişiye ait bir veya daha fazla kayıttan konuşmacı vektörü hesaplar |
| `codex-rule` | Intel GPU'nun Codex sandbox'ı içinde çalışması için bir Codex kuralı yazdırır |

Çekimleri dinlemek için [çıktı klasöründeki](../references/voices.md#output) `index.html` dosyasını aç.

## Donanım

Intel grafik (XPU), NVIDIA (CUDA), Apple Silicon (MPS) veya CPU üzerinde çalışır. Bkz. [cihaz gereksinimleri, disk alanı ve süreler](../references/hardware.md) ve [Codex'te Intel GPU kurulumu](../references/troubleshooting.md#intel-gpu).

## Neler yapamaz

- Doğal, yalnızca İngilizce konuşma üretmek veya klonlanan konuşmacıyı tutarlı biçimde yakalamak. Bkz. [ölçülen doğruluk](../references/accuracy.md).
- Çince bir referanstan doğrudan klonlarken İngilizceyi güvenilir biçimde telaffuz etmek. [Konuşmacı vektörü karıştırmayı](../references/accuracy.md#mixed-chinese-english-lines) kullan.
- Modeli ince ayarlamak (fine-tune). Bkz. [ince ayar sonuçları](../references/voices.md#fine-tuning).

## Lisans

- Skill [MIT lisanslıdır](../LICENSE). Model ağırlıkları, kayıtlar ve konuşmacı vektörleri ayrıca sağlanır.
- BlueMagpie-TTS kodu ve ağırlıkları Apache-2.0 altında ticari kullanıma izin verir. Bkz. [upstream lisansları ve ses izinleri](../references/license.md).

## Yazarın diğer içerikleri

15 dilde [oyun geliştirme için yapay zekâ araçları](https://terryl.in/tr/blog).
