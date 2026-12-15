# فهرس الأدوات — Tools Index

كل أداة هنا **موجودة فعلاً** و**بتتحدّث**، واتأكدت منها يوم **13 ديسمبر 2026** من GitHub نفسه (مش من الذاكرة): موجودة؟ متوقفة (archived)؟ آخر تحديث إمتى؟ الرخصة إيه؟

**الرخص:** معظم الأدوات برخصة MIT أو Apache-2.0 أو GPL — وكلها مجانية ومفتوحة المصدر. فيه كام أداة برخصة حرة تانية (BSD / ISC / Unlicense / HPND / ImageMagick) وكلها كمان مجانية بالكامل ومفتوحة المصدر، مفيش واحدة محتاجة دفع.

**مفيش أداة مدفوعة في الريبو ده.** أي أداة بتطلب اشتراك أو ترخيص مدفوع اتشالت.

قسم **Virtual_Tours** (رقم 5) اتأكدت منه يوم **15 ديسمبر 2026** بنفس الطريقة. فيه استثناء واحد: **Hugin** مشروعها على SourceForge مش GitHub، فاتأكدت منه من موقعه الرسمي.

---

## 1) Scripts — الفكرة والبحث والسكريبت

| الأداة | الرخصة | آخر تحديث | بتعمل إيه | إزاي ننادي عليها |
|---|---|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | MIT | 2026-12 | بيشغّل موديلات ذكاء اصطناعي على جهازك من غير حساب ولا إنترنت | `ollama run <model>` |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT | 2026-12 | نفس الفكرة بس أخف، بيشتغل على أجهزة ضعيفة ومن غير كارت شاشة | `llama-cli -m model.gguf -p "..."` |
| [Fabric](https://github.com/danielmiessler/Fabric) | MIT | 2026-12 | أوامر جاهزة (prompts) للسكريبت والتلخيص وتحليل الأفكار | `fabric -p <pattern>` |
| [SearXNG](https://github.com/searxng/searxng) | AGPL-3.0 | 2026-12 | محرك بحث خاص بك، بيجمع نتايج من محركات كتير من غير حساب ولا API key | Docker / من المتصفح |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | Apache-2.0 | 2026-11 | بيحوّل صفحة ويب لنص نضيف تقدر تقرا منه وتقتبس | من Python: `AsyncWebCrawler` |

## 2) Audio — الصوت

| الأداة | الرخصة | آخر تحديث | بتعمل إيه | إزاي ننادي عليها |
|---|---|---|---|---|
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | 2026-12 | تحويل النص لصوت طبيعي، **فيه أصوات عربية جاهزة** | `python -m piper_tts -m ar_JO-kareem-medium -f out.wav -- "النص"` |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | 2026-11 | تفريغ الصوت لنص بسرعة (الأنسب للبداية) | `WhisperModel("small")` |
| [Whisper](https://github.com/openai/whisper) | MIT | 2026-08 | النسخة الأصلية، بتتعرف على أكتر من 90 لغة منها العربي | `whisper audio.mp3 --language ar` |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | 2026-12 | نفس Whisper بلغة C++، بيشتغل على أي جهاز | `whisper-cli -m model.bin -f audio.wav` |
| [WhisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | 2026-11 | تفريغ + توقيت لكل كلمة (أساس السب تايتلز المظبوطة) | `whisperx audio.mp3 --language ar` |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | Apache-2.0 أو MIT | 2026-11 | شيل دوشة الخلفية من الصوت | `deep-filter audio.wav` |
| [Silero VAD](https://github.com/snakers4/silero-vad) | MIT | 2026-11 | بيفرّق بين الكلام والسكوت | من Python |
| [Audacity](https://github.com/audacity/audacity) | GPL-2.0 | 2026-12 | تعديل صوت باليد | برنامج بواجهة |
| [Pedalboard](https://github.com/spotify/pedalboard) | GPL-3.0 | 2026-11 | مؤثرات صوت من داخل الكود | `from pedalboard import ...` |
| [Librosa](https://github.com/librosa/librosa) | ISC | 2026-12 | تحليل الصوت (الطول، السرعة، البصمة) | `librosa.load(...)` |

## 3) Visuals — الصور

| الأداة | الرخصة | آخر تحديث | بتعمل إيه | إزاي ننادي عليها |
|---|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | 2026-12 | توليد صور بالذكاء الاصطناعي على جهازك بواجهة عُقد | برنامج بواجهة |
| [Diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | 2026-12 | توليد صور بالكود | `DiffusionPipeline.from_pretrained(...)` |
| [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | AGPL-3.0 | 2026-03 | واجهة أبسط لتوليد الصور | برنامج بواجهة |
| [rembg](https://github.com/danielgatis/rembg) | MIT | 2026-12 | شيل خلفية صورة في ثانية | `rembg i in.png out.png` |
| [backgroundremover](https://github.com/nadermx/backgroundremover) | MIT | 2026-07 | شيل خلفية للصور **والفيديو** | `backgroundremover -i in.mp4 -o out.mov` |
| [BiRefNet](https://github.com/ZhengPeng7/BiRefNet) | MIT | 2026-12 | شيل خلفية بجودة أعلى (أبطأ) | من Python |
| [Pillow](https://github.com/python-pillow/Pillow) | HPND | 2026-12 | قص، تصغير، كتابة، ومعالجة مجلد كامل | `from PIL import Image` |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick | 2026-12 | تحويل وتجهيز صور بأمر واحد | `magick in.png -resize 1080x out.png` |
| [Upscayl](https://github.com/upscayl/upscayl) | AGPL-3.0 | 2026-12 | تكبير الصور من غير بكسلة | برنامج بواجهة |

## 4) Video_Automation — الفيديو

| الأداة | الرخصة | آخر تحديث | بتعمل إيه | إزاي ننادي عليها |
|---|---|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL-2.0+ | 2026-12 | قص، دمج، حرق سب تايتلز، ضغط، تحويل | `ffmpeg -i in.mp4 ...` |
| [MoviePy](https://github.com/Zulko/moviepy) | MIT | 2026-08 | مونتاج بالكود: صور + صوت + مؤثرات | `from moviepy import ...` |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | Unlicense | 2026-12 | قص السكوت أوتوماتيك | `auto-editor in.mp4` |
| [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) | MIT | 2026-12 | تحرير سب تايتلز باليد | برنامج بواجهة |
| [OBS Studio](https://github.com/obsproject/obs-studio) | GPL-2.0 | 2026-12 | تسجيل الشاشة والكاميرا | برنامج بواجهة |
| [OpenShot](https://github.com/OpenShot/openshot-qt) | GPL-3.0 | 2026-12 | مونتاج بالسحب والإفلات | برنامج بواجهة |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | 2026-12 | تنزيل فيديو (لمحتواك أو اللي ليك حق فيه) | `yt-dlp <URL>` |
| [Argos Translate](https://github.com/argosopentech/argos-translate) | MIT | 2026-11 | ترجمة السب تايتلز أوفلاين | `argospm install translate-en_ar` |
| [LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) | AGPL-3.0 | 2026-12 | خدمة ترجمة كاملة تشتغل على جهازك | Docker |

## 5) Virtual_Tours — الجولات الافتراضية

| الأداة | الرخصة | آخر تحديث | بتعمل إيه | إزاي ننادي عليها |
|---|---|---|---|---|
| [Meshroom](https://github.com/alicevision/Meshroom) | MPL-2.0 | 2026-12 | يحوّل صور كتير لمجسّم ثلاثي الأبعاد بواجهة سهلة: تسحب الصور وتدوس Start | برنامج بواجهة |
| [AliceVision](https://github.com/alicevision/AliceVision) | MPL-2.0 | 2026-12 | المحرك اللي شغال جوّه Meshroom، لو حبيت تشغّله من غير واجهة | `meshroom_photogrammetry --input images --output out` |
| [COLMAP](https://github.com/colmap/colmap) | BSD-3-Clause | 2026-12 | بيحدّد مكان كل صورة في المكان — الأساس اللي أدوات الـ 3D كلها بتبدأ منه | `colmap automatic_reconstructor --workspace_path out --image_path images` |
| [OpenSplat](https://github.com/WebODM/OpenSplat) | AGPL-3.0 | 2026-11 | يبني مشهد Gaussian Splat من مجلد صور، وبيشتغل على المعالج العادي كمان | `opensplat images/ -o scene.ply -n 2000` |
| [gsplat](https://github.com/nerfstudio-project/gsplat) | Apache-2.0 | 2026-12 | نفس فكرة الـ splat بس كمكتبة للكود، وأسرع على كارت NVIDIA | من Python |
| [SuperSplat](https://github.com/playcanvas/supersplat) | MIT | 2026-12 | محرر ومشاهد للمشاهد الـ splat في المتصفح: قص الزيادة وتصدير ملف جاهز للنشر | من المتصفح: superspl.at/editor |
| [Pannellum](https://github.com/mpetroff/pannellum) | MIT | 2026-11 | مشاهد 360 خفيف تحطه في أي صفحة ويب | سطرين HTML في صفحتك |
| [model-viewer](https://github.com/google/model-viewer) | Apache-2.0 | 2026-12 | يعرض مجسّم 3D في الصفحة، وكمان بالواقع المعزز على الموبايل | `<model-viewer src="scene.glb">` |
| [three.js](https://github.com/mrdoob/three.js) | MIT | 2026-12 | مكتبة الجرافيكس اللي معظم مشاهدات الويب مبنية عليها | `import * as THREE from "three"` |
| [Blender](https://github.com/blender/blender) | GPL | 2026-12 | تنظيف المجسّم: قص الزيادة، ضغط الملف، تصدير GLB | برنامج بواجهة |
| [Hugin](https://hugin.sourceforge.net/) | GPL-2.0 | 2026-11 | يلزق صور كتير متجاورة في صورة 360 واحدة (stitching) | برنامج بواجهة / `hugin_executor --stitching project.pto` |

**ملاحظة:** GitHub بيعرض رخصة Meshroom و AliceVision و COLMAP و Blender كـ `NOASSERTION` لأنه مش بيعرف يقراها أوتوماتيك، بس ملف الرخصة جوّه كل واحد منهم مكتوب فيه صريح: MPL-2.0 و MPL-2.0 و BSD-3-Clause و GPL. التفاصيل والوصفات في [`Virtual_Tours/README.md`](Virtual_Tours/README.md).

**الإجمالي: 44 أداة متأكد منها وموجودة وبتتحدّث** (منهم Hugin اللي مش على GitHub — اتأكدت منه من موقعه الرسمي).

---

## أدوات فكّرت فيها ورفضتها (وليه)

| الأداة | السبب |
|---|---|
| [rhasspy/piper](https://github.com/rhasspy/piper) | اتقفلت (archived) في أغسطس 2025. اتستبدلت بـ [piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) اللي في الجدول فوق. |
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | آخر تحديث أغسطس 2024، والشركة قفلت. مشروع متوقف عملياً. |
| [coqui-ai/STT](https://github.com/coqui-ai/STT) | آخر تحديث مارس 2024. متوقف. |
| [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | اتقفل (archived) في أبريل 2024. |
| [jianfch/stable-ts](https://github.com/jianfch/stable-ts) | اتقفل (archived). البديل الشغال: WhisperX. |
| [Sanster/IOPaint](https://github.com/Sanster/IOPaint) | اتقفل (archived) في أبريل 2025. |
| [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) | آخر تحديث أبريل 2025 (أكتر من سنة ونص). مش هنبني عليه. |
| [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | آخر تحديث أغسطس 2025، ومش موجّه للعربي. اخترنا Piper للأصوات العربية. |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | رخصته مخصّصة اسمها "Open WebUI License" فيها شروط على العلامة، مش MIT/Apache/GPL. |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | رخصته "fair-code" (Sustainable Use) — مش مفتوحة المصدر بالكامل، وفيها قيود على الاستخدام التجاري. |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | رخصته مجانية للأفراد بس، ومحتاجة **ترخيص مدفوع** للشركات الكبيرة. مفيش مدفوع هنا. |
| [nerfstudio-project/nerfstudio](https://github.com/nerfstudio-project/nerfstudio) | آخر تحديث يوليو 2025 (أكتر من سنة ونص). الجزء اللي بيتحدّث منه فعلاً هو `gsplat` وهو في الجدول فوق، وOpenSplat بيغطي نفس الشغل. |
| [graphdeco-inria/gaussian-splatting](https://github.com/graphdeco-inria/gaussian-splatting) | المرجع الأصلي للبحث (آخر تحديث أكتوبر 2025)، ورخصته مش واضحة على GitHub (`NOASSERTION`). البديل العملي: OpenSplat. |
| [colmap/pycolmap](https://github.com/colmap/pycolmap) | اتقفل (archived) في يوليو 2024. |
| [antimatter15/splat](https://github.com/antimatter15/splat) | مشاهد splat بسيط، آخر تحديث نوفمبر 2025. SuperSplat أحدث وأكتر اكتمال. |
| [ndevenish/Hugin](https://github.com/ndevenish/Hugin) | مرآة قديمة على GitHub، اتقفلت سنة 2016. Hugin نفسه على SourceForge وهو اللي في الجدول. |

## إزاي نتأكد تاني في المستقبل؟

1. افتح لينك الأداة على GitHub.
2. لو مكتوب فوق **"This repository has been archived"** — يعني اتقفلت، دوّر على بديل.
3. شوف تاريخ آخر تحديث (آخر commit). لو بقالها سنة+ من غير تحديث، خد بالك.
4. شوف ملف `LICENSE` في الريبو: لازم يبقى مفتوح المصدر.
