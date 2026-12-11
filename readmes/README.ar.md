# bluemagpie-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex لنموذج BlueMagpie-TTS (藍鵲) من OpenFormosa. ولّد على جهازك كلامًا بالماندرين التايوانية، بما فيه الجمل التي تمزج الصينية بالإنجليزية.

## مقالات ذات صلة

- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) ⭐ | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## ماذا يفعل

- يقرأ النص بصوت `female_voice` أو `hung_yi_lee`.
- ينسخ تسجيلًا مأذونًا دون نص مكتوب، ويحفظ متجهات متحدث قابلة لإعادة الاستخدام للمزج.
- بعد الإعداد يولّد جملًا مفردة أو دفعات دون اتصال، بصيغتي WAV وMP3 افتراضيًا وOGG اختياريًا.
- يتحقق من الكلمات المنطوقة باستخدام Whisper عبر `--verify`.

## التثبيت

Claude Code
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.claude/skills/bluemagpie-tts
```

Codex
```
git clone https://github.com/terrylinooo/bluemagpie-tts ~/.agents/skills/bluemagpie-tts
```

أو اطلب من الوكيل تثبيته.
```
Install this skill: https://github.com/terrylinooo/bluemagpie-tts
```

لمشروع واحد فقط، انسخه بـ clone إلى `.claude/skills/bluemagpie-tts` (Claude Code) أو `.agents/skills/bluemagpie-tts` (Codex) داخل المشروع. أعد تشغيل الوكيل إذا لم يظهر الـ skill.

يتطلب الإعداد Linux أو macOS (Apple Silicon) وPython 3.9+ و`git` و[`uv`](https://docs.astral.sh/uv/) و`curl` و`ffmpeg`.

## الاستخدام

ابدأ بـ `doctor`. راجع خطة `setup` قبل الموافقة على التثبيت.

Claude Code
```
/bluemagpie-tts doctor
/bluemagpie-tts setup
/bluemagpie-tts say 這個 feature 明天上線。
/bluemagpie-tts say 今天天氣真好。 with the hung_yi_lee voice, 3 versions
/bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
/bluemagpie-tts centroid from a.wav b.wav c.wav
```

Codex (اكتب `$` أو اختر الـ skill عبر `/skills`)
```
$bluemagpie-tts doctor
$bluemagpie-tts setup
$bluemagpie-tts say 這個 feature 明天上線。
$bluemagpie-tts clone me.wav 週末我帶著相機去海邊散步，夕陽很美。
```

### أو اطلبها بكلامك

اطلب بلغة عادية.
```
اقرأ «這個 feature 明天上線» بلكنة تايوانية باستخدام BlueMagpie
انسخ صوتي من me.wav وقل «週末我帶著相機去海邊散步»، 3 نسخ
اصنع متجه متحدث من مقاطعي الثلاثة واقرأ هذه الجملة مع نطق الإنجليزية نطقًا صحيحًا
```

| الأمر الفرعي | ماذا يفعل |
|---|---|
| `doctor` | فحص للقراءة فقط للعتاد والقرص والأدوات وما هو مثبت |
| `setup` | يعرض خطة التثبيت، ثم يثبّت بعد موافقتك |
| `say` | يقرأ النص بصوت مدمج |
| `clone` | يقرأ النص بصوت تسجيلك أو متجه المتحدث، مع إمكانية مزجه بصوت مدمج |
| `centroid` | يحسب متجه متحدث من مقطع واحد أو أكثر للشخص نفسه |
| `codex-rule` | يطبع قاعدة Codex لتعمل Intel GPU داخل sandbox الخاص بـ Codex |

افتح `index.html` في [مجلد الإخراج](../references/voices.md#output) للاستماع إلى النسخ.

## العتاد

يعمل على رسوميات Intel (XPU) أو NVIDIA (CUDA) أو Apple Silicon (MPS) أو CPU. راجع [متطلبات الجهاز ومساحة القرص والتوقيتات](../references/hardware.md) و[إعداد Intel GPU في Codex](../references/troubleshooting.md#intel-gpu).

## ما لا يستطيع فعله

- إنتاج كلام إنجليزي طبيعي فقط، أو مطابقة المتحدث المنسوخ بثبات. راجع [الدقة المقيسة](../references/accuracy.md).
- نطق الإنجليزية بشكل موثوق عند النسخ المباشر من مرجع صيني. استخدم [المزج بمتجه المتحدث](../references/accuracy.md#mixed-chinese-english-lines).
- الضبط الدقيق للنموذج. راجع [نتائج الضبط الدقيق](../references/voices.md#fine-tuning).

## الترخيص

- الـ skill مرخّص بـ [رخصة MIT](../LICENSE). أوزان النموذج والتسجيلات ومتجهات المتحدث تُوفَّر بشكل منفصل.
- تسمح شيفرة BlueMagpie-TTS وأوزانه بالاستخدام التجاري بموجب Apache-2.0. راجع [تراخيص المصدر الأصلي وأذونات الأصوات](../references/license.md).

## المزيد من المؤلف

[أدوات ذكاء اصطناعي لتطوير الألعاب](https://terryl.in/ar/blog) بـ 15 لغة.
