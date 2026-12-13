# Workflows — وصفات جاهزة للتشغيل

المجلد ده هو "المطبخ". كل ملف هنا بيعمل خطوة كاملة من أولها لآخرها، بأمر واحد. مش محتاج تفهم الكود — محتاج تعرف الأمر بس.

## الملفات

| الملف | بيعمل إيه |
|---|---|
| `01_voice_over.py` | تحويل النص لصوت + تنظيف الصوت + دمج موسيقى خلفية |
| `02_subtitles.py` | تفريغ الكلام لسب تايتلز + ترجمة + حرقها في الفيديو |
| `03_images.py` | شيل خلفية الصور + تجهيزها على مقاس الفيديو |
| `04_video.py` | تركيب صور على صوت + قص الصمت + ضغط |
| `05_full_pipeline.sh` | كل اللي فوق ورا بعض في أمر واحد |
| `requirements.txt` | الحزم اللي محتاجينها (كلها مجانية) |
| `config.example.env` | إعدادات مشروعك (انسخه لـ `.env`) |

---

## خطوة صفر: جهّز جهازك (مرة واحدة بس)

**١. Python**
نزّله من [python.org/downloads](https://www.python.org/downloads/).
على Windows: في أول شاشة **علّم على `Add python.exe to PATH`** قبل `Install Now`. لو فوّتت دي، الأوامر مش هتشتغل.

**٢. FFmpeg**
نزّله من [ffmpeg.org/download.html](https://ffmpeg.org/download.html) وحطه على `PATH`.
للتأكد إنه شغال، افتح Terminal واكتب:
```
ffmpeg -version
```
لو طلع رقم نسخة، تمام. لو طلع "command not found"، يبقى مش على `PATH`.

## خطوة ١: نزّل الحزم (مرة واحدة بس)

افتح Terminal جوّه مجلد `Workflows` واكتب:

```
python -m venv .venv
```

بعدين فعّل البيئة:

- **Windows (PowerShell)**: `.venv\Scripts\Activate.ps1`
- **Windows (CMD)**: `.venv\Scripts\activate.bat`
- **Mac / Linux**: `source .venv/bin/activate`

وبعدها:

```
pip install -r requirements.txt
```

> **ليه بنعمل البيئة دي؟** عشان الحزم تتحط في مجلد جوّه المشروع، ومتبوّظش برامج تانية على جهازك.

## خطوة ٢: نزّل صوت عربي (مرة واحدة بس)

```
python 01_voice_over.py download --voice ar_JO-kareem-medium
```

## الأوامر الجاهزة

### الصوت

```bash
# نص → صوت
python 01_voice_over.py tts script.txt -o voice.wav --voice ar_JO-kareem-medium

# تنظيف الصوت وظبط مستواه (-16 LUFS مناسب لليوتيوب)
python 01_voice_over.py clean voice.wav -o voice_clean.wav --mono

# دمج موسيقى خلفية هادية مع الفويس أوفر
python 01_voice_over.py mix voice_clean.wav -m music.mp3 -o audio_final.wav --music-volume 0.15
```

### السب تايتلز

```bash
# تفريغ الصوت لسب تايتلز (بيطلع ملف .srt وملف .txt)
python 02_subtitles.py make voice_clean.wav --lang ar --model small -o subs.srt

# ترجمة السب تايتلز (محتاج حزمة اللغة: argospm install translate-ar_en)
python 02_subtitles.py translate subs.srt --from ar --to en -o subs_en.srt

# حرق السب تايتلز في الفيديو
python 02_subtitles.py burn --video video.mp4 --srt subs.srt -o final.mp4
```

### الصور

```bash
# شيل خلفية كل صور مجلد
python 03_images.py bg --input-dir images --output-dir images_nobg

# تجهيز الصور على مقاس الريلز + كتابة أسفل الصورة
python 03_images.py batch --input-dir images --output-dir images_ready --size 1080x1920 --watermark "@حسابك"
```

### الفيديو

```bash
# تركيب الصور على الصوت → فيديو
python 04_video.py assemble --images images_ready --audio voice_clean.wav --out video.mp4 --size 1080x1920

# قص الصمت من تسجيل طويل
python 04_video.py cut --input recording.mp4 --output recording_cut.mp4

# ضغط الفيديو
python 04_video.py compress --input final.mp4 --output final_small.mp4 --crf 23
```

### كل حاجة مرة واحدة

```bash
bash 05_full_pipeline.sh
```

بيقرا `script.txt` وصور مجلد `images/`، وبيطلع لك `output/final.mp4`.

---

## مشروع كامل: من الصفر للفيديو

```bash
# ١) جهّز مجلد المشروع
mkdir my_video && cd my_video

# ٢) اكتب السكريبت
notepad script.txt        # على Windows
# nano script.txt         # على Mac/Linux

# ٣) حط صورك في مجلد images
mkdir images

# ٤) شغّل الخطوات
python ../Workflows/01_voice_over.py tts script.txt -o voice.wav
python ../Workflows/01_voice_over.py clean voice.wav -o voice_clean.wav --mono
python ../Workflows/02_subtitles.py make voice_clean.wav --lang ar -o subs.srt
python ../Workflows/03_images.py batch --input-dir images --output-dir images_ready --size 1080x1920
python ../Workflows/04_video.py assemble --images images_ready --audio voice_clean.wav --out video.mp4
python ../Workflows/02_subtitles.py burn --video video.mp4 --srt subs.srt -o final.mp4
```

---

## لو حصلت مشكلة

| المشكلة | الحل |
|---|---|
| `command not found: python` | Python مش متثبت، أو مش على PATH. أعد التنزيل وعلّم على `Add python.exe to PATH`. |
| `ffmpeg: command not found` | نزّل FFmpeg وحطه على PATH، وبعدها اقفل Terminal وافتحه تاني. |
| `Piper مش متثبت` | `pip install piper-tts` |
| `faster-whisper مش متثبت` | `pip install faster-whisper` |
| الحروف العربية طلعت مربعات في الفيديو | نزّل خط عربي (`Noto Sans Arabic` مثلاً) وغيّر `FontName` في `--style`. |
| التفريغ بطيء جداً | استخدم `--model tiny` أو `--model base` بدل `small`. |
| `moviepy` بيعمل خطأ في الاستيراد | اتأكد إن النسخة ٢ أو أحدث: `pip install "moviepy>=2.0"` |
| الصور طلعت مش مربعة أو فيها فراغات | استخدم `03_images.py batch --size` الأول، وبعدها `assemble` بنفس المقاس. |

---

## ⚠️ أمان

- **ممنوع** تحط أي مفتاح API أو باسورد أو بيانات شخصية في أي ملف هنا.
- لو محتاج إعدادات خاصة، انسخ `config.example.env` لـ `.env` — و`.env` مستثنى في `.gitignore` فمش بيطلع على GitHub.
- متشغّلش `pip install` على حزم مش عارفها من روابط عشوائية. الحزم اللي هنا كلها معروفة ومفتوحة المصدر.
