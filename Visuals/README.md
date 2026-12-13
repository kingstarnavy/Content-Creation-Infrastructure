# Visuals — الصور

المجلد ده لكل حاجة بصرية: توليد صور، شيل خلفية، تجهيز الصور للفيديو، وتكبير الجودة.

## الأدوات

| الأداة | الرخصة | آخر تحديث | بتعمل إيه | إزاي ننادي عليها |
|---|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | 2026-12 | توليد صور بالذكاء الاصطناعي على جهازك، بواجهة "عُقد" تقدر توصل بيها خطوات كاملة | برنامج بواجهة |
| [Diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | 2026-12 | توليد صور بالكود، لو عايز تسلّس العمل أو تعمله دفعة واحدة | `DiffusionPipeline.from_pretrained(...)` |
| [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | AGPL-3.0 | 2026-03 | واجهة أبسط من ComfyUI لتوليد الصور | برنامج بواجهة |
| [rembg](https://github.com/danielgatis/rembg) | MIT | 2026-12 | شيل خلفية صورة في ثانية، ويطلع لك PNG بخلفية شفافة | `rembg i in.png out.png` |
| [backgroundremover](https://github.com/nadermx/backgroundremover) | MIT | 2026-07 | شيل خلفية للصور **والفيديو** (بيشتغل مع FFmpeg) | `backgroundremover -i in.mp4 -o out.mov` |
| [BiRefNet](https://github.com/ZhengPeng7/BiRefNet) | MIT | 2026-12 | شيل خلفية بجودة أعلى، خصوصاً الشعر والحواف (أبطأ) | من Python |
| [Pillow](https://github.com/python-pillow/Pillow) | HPND | 2026-12 | قص، تصغير، كتابة على الصورة، وتجهيز مجلد كامل مرة واحدة | `from PIL import Image` |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick | 2026-12 | تحويل وتجهيز صور بالأمر (حجم، صيغة، دفعة) | `magick in.png -resize 1080x out.png` |
| [Upscayl](https://github.com/upscayl/upscayl) | AGPL-3.0 | 2026-12 | تكبير الصورة من غير ما تبقى مبكسلة | برنامج بواجهة |

## إزاي بنستخدمهم مع بعض

1. **الصورة الأساسية**: من ComfyUI (أو Diffusers لو بتشتغل بالكود).
2. **شيل الخلفية**: rembg لو الصورة بسيطة، BiRefNet لو فيها شعر أو تفاصيل.
3. **التجهيز للفيديو**: Pillow يقصّها ويظبطها على مقاس الفيديو (مثلاً 1080×1920 للريلز/شورتس).
4. **الجودة**: Upscayl يكبّرها لو كانت صغيرة.
5. **الكتابة**: Pillow يكتب عنوان أو لوغو على الصورة.

## مقاسات مهمة

| المنصة | المقاس |
|---|---|
| يوتيوب (عرضي) | 1920×1080 |
| ريلز / شورتس / تيك توك (طولي) | 1080×1920 |
| مربع (انستجرام فيد) | 1080×1080 |
| ثامبنيل يوتيوب | 1280×720 |

## أوامر جاهزة

```bash
# شيل خلفية صورة واحدة
rembg i image.png image_nobg.png

# شيل خلفية مجلد كامل — من السكربت الجاهز
python Workflows/03_images.py bg --input-dir images --output-dir images_nobg

# تجهيز الصور لمقاس الريلز مع كتابة صغيرة أسفل الصورة
python Workflows/03_images.py batch --input-dir images --output-dir images_ready --size 1080x1920 --watermark "@حسابك"
```

## ملاحظات صريحة

- **توليد الصور محتاج جهاز قوي.** ComfyUI و Diffusers و WebUI كلهم محتاجين كارت شاشة (GPU) كويس. من غير كارت شاشة بيشتغلوا بس ببطء شديد. لو جهازك عادي، استخدم صور جاهزة أو مولّدة من أدوات ويب مجانية لحد ما تجهّز جهاز.
- **شيل الخلفية شغال على أي جهاز** — rembg خفيف وسريع ومش محتاج كارت شاشة.
- **متعتمدش على صورة واحدة**: اعمل ٤-٦ نسخ واختار أحسنهم.
- **حقوق الصور**: لو هتستخدم صور من النت، اتأكد إنها مسموح باستخدامها. المولّدة على جهازك أسهل في الموضوع ده.
