# Video_Automation — الفيديو

المجلد ده آخر مرحلة: تركيب الفيديو، السب تايتلز، القص الأوتوماتيك، والتصدير.

## الأدوات

| الأداة | الرخصة | آخر تحديث | بتعمل إيه | إزاي ننادي عليها |
|---|---|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL-2.0+ | 2026-12 | العمود الفقري: قص، دمج، حرق سب تايتلز، ضغط، تحويل صيغ | `ffmpeg -i in.mp4 ...` |
| [MoviePy](https://github.com/Zulko/moviepy) | MIT | 2026-08 | مونتاج بالكود: تحط صور على صوت، تضيف مؤثرات، تصدّر MP4 | `from moviepy import ...` |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | Unlicense | 2026-12 | بيقص السكوت والصمت من الفيديو لوحده | `auto-editor in.mp4` |
| [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) | MIT | 2026-12 | تحرير سب تايتلز باليد (تظبيط التوقيت والنص) | برنامج بواجهة |
| [OBS Studio](https://github.com/obsproject/obs-studio) | GPL-2.0 | 2026-12 | تسجيل الشاشة والكاميرا والبث | برنامج بواجهة |
| [OpenShot](https://github.com/OpenShot/openshot-qt) | GPL-3.0 | 2026-12 | مونتاج بالسحب والإفلات لما تحتاج تظبيط بالعين | برنامج بواجهة |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | 2026-12 | تنزيل فيديو (محتواك أو اللي ليك حق فيه) | `yt-dlp <URL>` |
| [Argos Translate](https://github.com/argosopentech/argos-translate) | MIT | 2026-11 | ترجمة السب تايتلز أوفلاين (عربي ↔ إنجليزي وغيرهم) | `argospm install translate-en_ar` |
| [LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) | AGPL-3.0 | 2026-12 | خدمة ترجمة كاملة تشتغل على جهازك بـ API | Docker |

## إزاي بنستخدمهم مع بعض

**فيديو بسيط من صور + صوت:**
1. الصور جاهزة من مجلد `Visuals` (مقاس موحّد).
2. الصوت جاهز من مجلد `Audio` (فويس أوفر منظّف).
3. MoviePy يركّب الصور على الصوت ويطلع `video.mp4`.
4. faster-whisper يطلع سب تايتلز من الصوت.
5. FFmpeg يحرق السب تايتلز في الفيديو → `final.mp4`.

**فيديو مسجّل بكاميرا:**
1. تسجّل بـ OBS.
2. auto-editor يقص الصمت.
3. WhisperX يطلع سب تايتلز.
4. FFmpeg يحرقها ويضغط الملف.

## أوامر جاهزة

```bash
# حرق سب تايتلز في فيديو (أهم أمر في المجلد ده)
ffmpeg -y -i video.mp4 -vf "subtitles=subs.srt:force_style='FontName=Arial,FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Alignment=2,MarginL=25,MarginR=25,MarginV=45'" -c:a copy final.mp4

# قص أول ٣٠ ثانية
ffmpeg -y -ss 0 -t 30 -i video.mp4 -c copy cut.mp4

# ضغط الفيديو من غير ما تخسر جودة كتير
ffmpeg -y -i video.mp4 -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 192k small.mp4

# قص الصمت أوتوماتيك
auto-editor video.mp4
```

أو من السكربتات الجاهزة:

```bash
python Workflows/04_video.py assemble --images images_ready --audio voice_clean.wav --out video.mp4 --size 1080x1920
python Workflows/02_subtitles.py burn --video video.mp4 --srt subs.srt --out final.mp4
```

## نصائح التصدير

| المنصة | المقاس | ملاحظات |
|---|---|---|
| يوتيوب | 1920×1080 أو 1080×1920 | `-crf 20` لجودة أعلى |
| ريلز / شورتس / تيك توك | 1080×1920 | خلي النص في وسط الشاشة، بعيد عن الأزرار |
| واتساب | 720p | `-crf 26` عشان الحجم يبقى صغير |

## ملاحظات

- **السب تايتلز العربي محتاج خط عربي.** لو الحروف طلعت مربعات، نزّل خط زي `Noto Sans Arabic` وغيّر `FontName` في الأمر.
- **احرق السب تايتلز في آخر خطوة**، بعد أي قص أو تعديل. لو حرقتها الأول وهتقص، التوقيت هيبوظ.
- **الفيديوهات مش بترفع على GitHub** — بتفضل على جهازك.
