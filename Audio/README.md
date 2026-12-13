# Audio — الصوت

المجلد ده لكل حاجة صوتية: تحويل النص لصوت، تنظيف التسجيل، وتحويل الكلام لمكتوب.

## الأدوات

| الأداة | الرخصة | آخر تحديث | بتعمل إيه | إزاي ننادي عليها |
|---|---|---|---|---|
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | 2026-12 | تحويل النص لصوت طبيعي. **فيه أصوات عربية جاهزة** زي `ar_JO-kareem-medium`. | `python -m piper_tts -m ar_JO-kareem-medium -f out.wav -- "النص"` |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | 2026-11 | تفريغ الصوت لنص بسرعة ومن غير كارت شاشة قوي. **ده اللي بنستخدمه في التفريغ.** | `WhisperModel("small")` |
| [Whisper](https://github.com/openai/whisper) | MIT | 2026-08 | النسخة الأصلية من OpenAI. بتتعرف على أكتر من ٩٠ لغة منها العربي. | `whisper audio.mp3 --language ar` |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | 2026-12 | نفس Whisper بلغة C++، بيشتغل على أي جهاز حتى الموبايل. | `whisper-cli -m model.bin -f audio.wav` |
| [WhisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | 2026-11 | تفريغ + توقيت دقيق لكل كلمة. ده اللي بيخلي السب تايتلز مظبوطة على الكلام. | `whisperx audio.mp3 --language ar` |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | Apache-2.0 أو MIT | 2026-11 | بيشيل دوشة الخلفية (مروحة، تكييف، شارع) ويسيب الصوت لوحده. | `deep-filter audio.wav` |
| [Silero VAD](https://github.com/snakers4/silero-vad) | MIT | 2026-11 | بيفرّق بين الكلام والسكوت — أساس القص الأوتوماتيك. | من Python |
| [Audacity](https://github.com/audacity/audacity) | GPL-2.0 | 2026-12 | برنامج تعديل صوت باليد: قص، تلاشي، إزالة نويز يدوي. | برنامج بواجهة |
| [Pedalboard](https://github.com/spotify/pedalboard) | GPL-3.0 | 2026-11 | مؤثرات صوت (ريفيرب، كومبريسر) من داخل الكود. | `from pedalboard import ...` |
| [Librosa](https://github.com/librosa/librosa) | ISC | 2026-12 | تحليل الصوت: الطول، السرعة، الموجات. | `librosa.load(...)` |

## إزاي بنستخدمهم مع بعض

**السيناريو الأول: فويس أوفر من غير ما تسجّل بصوتك**
1. تكتب السكريبت في ملف `script.txt`.
2. Piper يقراه بصوت عربي: يطلع لك `voice.wav`.
3. FFmpeg ينضّفه ويظبط مستوى الصوت: يطلع `voice_clean.wav`.
4. faster-whisper يفرّغه لنص + سب تايتلز (عشان تتأكد إن اللي اتقال هو اللي كتبته).

**السيناريو التاني: عندك تسجيل بصوتك**
1. تسجّل بصوتك (موبايل أو OBS).
2. DeepFilterNet يشيل الدوشة.
3. FFmpeg يظبط المستوى ويقص الصمت من الأول والآخر.
4. WhisperX يفرّغ الكلام ويطلع سب تايتلز متظبطة.

## أوامر جاهزة

```bash
# ١) نزّل صوت عربي (مرة واحدة)
python -m piper_tts.download_voices ar_JO-kareem-medium

# ٢) حوّل النص لصوت
python -m piper_tts -m ar_JO-kareem-medium -f voice.wav --input-file script.txt

# ٣) نظّف الصوت وظبط المستوى (بيستخدم FFmpeg)
ffmpeg -y -i voice.wav -af "highpass=f=90,lowpass=f=12000,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 voice_clean.wav

# ٤) شيل الدوشة بـ DeepFilterNet (لو متثبت)
deep-filter voice.wav
```

أو من السكربت الجاهز:

```bash
python Workflows/01_voice_over.py tts script.txt -o voice.wav --voice ar_JO-kareem-medium
python Workflows/01_voice_over.py clean voice.wav -o voice_clean.wav
```

## الأصوات العربية في Piper

الأصوات العربية المتاحة (من قايمة أصوات Piper الرسمية): `ar_JO-kareem-medium` و `ar_JO-kareem-low` و `ar_JO-clartts-medium`.
ابدأ بـ `ar_JO-kareem-medium` — توازن كويس بين الجودة والسرعة. لو جهازك بطيء جرّب `-low`.

## ملاحظات

- **سر الصوت الحلو مش الموديل، ده التسجيل النضيف.** سجّل في أوضة فيها سجاد وستاير، وبعد عن المروحة.
- **مستوى الصوت المستهدف -16 LUFS** مناسب لليوتيوب والسوشيال. الأمر فوق بيظبطه لوحده.
- **الملفات الصوتية مش بترفع على GitHub** (`.gitignore` مستثنيها). بتفضل على جهازك.
