# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Một skill không chính thức cho Claude Code và Codex dùng BlueMagpie-TTS (藍鵲) của OpenFormosa. Tạo giọng nói tiếng Hoa giọng Đài Loan ngay trên máy của bạn, kể cả những câu trộn tiếng Trung và tiếng Anh.

## Bài viết liên quan

- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Skill làm được gì

- Đọc văn bản bằng `female_voice` hoặc `hung_yi_lee`.
- Sao chép giọng từ bản ghi được phép mà không cần bản chép lời, và lưu vector người nói để dùng lại khi pha trộn.
- Sau khi cài đặt, tạo từng câu hoặc theo lô mà không cần mạng, mặc định xuất WAV và MP3, có thể chọn thêm OGG.
- Kiểm tra các từ được đọc bằng Whisper qua `--verify`.

## Cài đặt

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

Hoặc nhờ agent cài giúp.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

Để dùng cho riêng một dự án, clone vào `.claude/skills/bluemagpie-tts` (Claude Code) hoặc `.agents/skills/bluemagpie-tts` (Codex) trong dự án. Khởi động lại agent nếu skill không hiện ra.

Bước setup cần Linux hoặc macOS (Apple Silicon), Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `curl` và `ffmpeg`.

## Cách dùng

Bắt đầu bằng `doctor`. Xem kế hoạch của `setup` trước khi đồng ý cài đặt.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (gõ `$` hoặc chọn skill bằng `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### Hoặc chỉ cần nói

Cứ yêu cầu bằng lời bình thường.
```
Đọc 「這個 feature 明天上線」 bằng giọng Đài Loan với BlueMagpie
Sao chép giọng tôi từ me.wav và đọc 「週末我帶著相機去海邊散步」, 3 phiên bản
Tạo vector người nói từ ba đoạn ghi âm của tôi và đọc câu này với phần tiếng Anh phát âm đúng
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra chỉ đọc phần cứng, ổ đĩa, công cụ và những gì đã cài |
| `setup` | Hiển thị kế hoạch cài đặt, cài sau khi bạn đồng ý |
| `say` | Đọc văn bản bằng giọng có sẵn |
| `clone` | Đọc văn bản bằng giọng từ bản ghi hoặc vector người nói của bạn, có thể pha với giọng có sẵn |
| `centroid` | Tính vector người nói từ một hoặc nhiều đoạn ghi âm của cùng một người |
| `codex-rule` | In ra quy tắc Codex để GPU Intel chạy được trong sandbox của Codex |

Mở `index.html` trong [thư mục đầu ra](../references/voices.md#output) để nghe các bản thu.

## Phần cứng

Chạy trên đồ họa Intel (XPU), NVIDIA (CUDA), Apple Silicon (MPS) hoặc CPU. Xem [yêu cầu thiết bị, dung lượng ổ đĩa và thời gian xử lý](../references/hardware.md) và [thiết lập GPU Intel trong Codex](../references/troubleshooting.md#intel-gpu).

## Skill không làm được gì

- Tạo giọng nói tự nhiên chỉ bằng tiếng Anh, hoặc giống người nói được sao chép một cách ổn định. Xem [độ chính xác đo được](../references/accuracy.md).
- Phát âm tiếng Anh ổn định khi sao chép trực tiếp từ bản ghi tham chiếu tiếng Trung. Hãy dùng [pha trộn vector người nói](../references/accuracy.md#mixed-chinese-english-lines).
- Fine-tune mô hình. Xem [kết quả fine-tune](../references/voices.md#fine-tuning).

## Giấy phép

- Skill dùng [giấy phép MIT](../LICENSE). Trọng số mô hình, bản ghi và vector người nói được cung cấp riêng.
- Mã nguồn và trọng số BlueMagpie-TTS cho phép dùng thương mại theo Apache-2.0. Xem [giấy phép upstream và quyền sử dụng giọng](../references/license.md).

## Thêm từ tác giả

[Công cụ AI cho phát triển game](https://terryl.in/vi/blog) bằng 15 ngôn ngữ.
