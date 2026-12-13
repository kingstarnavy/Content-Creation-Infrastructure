#!/usr/bin/env bash
# ============================================================
# 05_full_pipeline.sh — الفيديو كامل من أول السكريبت لآخر حرق سب تايتلز
# ============================================================
# الاستخدام:
#   1) حط سكريبتك في ملف script.txt (UTF-8)
#   2) حط صورك في مجلد images/
#   3) شغّل:  bash 05_full_pipeline.sh
# ============================================================

set -euo pipefail

SCRIPT_FILE="${SCRIPT_FILE:-script.txt}"
IMAGES_DIR="${IMAGES_DIR:-images}"
OUT_DIR="${OUT_DIR:-output}"
VOICE="${VOICE:-ar_JO-kareem-medium}"
LANG_CODE="${LANG_CODE:-ar}"
WHISPER_MODEL="${WHISPER_MODEL:-small}"
VIDEO_SIZE="${VIDEO_SIZE:-1080x1920}"

mkdir -p "$OUT_DIR"

echo "== ١) تحويل النص لصوت =="
python 01_voice_over.py tts "$SCRIPT_FILE" -o "$OUT_DIR/voice.wav" --voice "$VOICE"

echo "== ٢) تنظيف الصوت وظبط المستوى =="
python 01_voice_over.py clean "$OUT_DIR/voice.wav" -o "$OUT_DIR/voice_clean.wav" --mono

echo "== ٣) تفريغ الكلام لسب تايتلز =="
python 02_subtitles.py make "$OUT_DIR/voice_clean.wav" --lang "$LANG_CODE" --model "$WHISPER_MODEL" -o "$OUT_DIR/subs.srt"

echo "== ٤) تجهيز الصور على مقاس الفيديو =="
python 03_images.py batch --input-dir "$IMAGES_DIR" --output-dir "$OUT_DIR/images_ready" --size "$VIDEO_SIZE"

echo "== ٥) تركيب الصور على الصوت =="
python 04_video.py assemble --images "$OUT_DIR/images_ready" --audio "$OUT_DIR/voice_clean.wav" --out "$OUT_DIR/video.mp4" --size "$VIDEO_SIZE"

echo "== ٦) حرق السب تايتلز =="
python 02_subtitles.py burn --video "$OUT_DIR/video.mp4" --srt "$OUT_DIR/subs.srt" -o "$OUT_DIR/final.mp4"

echo ""
echo "✅ خلصنا. الفيديو النهائي: $OUT_DIR/final.mp4"
