#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
04_video.py — الفيديو: تركيب صور على صوت، قص الصمت، وضغط الملف النهائي.

أمثلة:
  python 04_video.py assemble --images images_ready --audio voice_clean.wav --out video.mp4 --size 1080x1920
  python 04_video.py cut --input recording.mp4 --output recording_cut.mp4
  python 04_video.py compress --input final.mp4 --output final_small.mp4 --crf 23
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def die(msg: str) -> None:
    print("\n✗ " + msg + "\n")
    sys.exit(1)


def ok(msg: str) -> None:
    print("\n✓ " + msg + "\n")


def run(cmd: list[str], cwd: str | None = None) -> None:
    print("$ " + " ".join(cmd))
    try:
        result = subprocess.run(cmd, cwd=cwd)
    except FileNotFoundError:
        die("مش لاقي الأمر: " + cmd[0] + ". اتأكد إنه متثبت ومضاف على PATH.")
    if result.returncode != 0:
        die("الأمر فشل (كود " + str(result.returncode) + "). شوف الرسالة اللي فوق.")


def parse_size(value: str) -> tuple[int, int]:
    try:
        width, height = value.lower().split("x")
        return int(width), int(height)
    except Exception:
        die("المقاس لازم يبقى بالشكل ده: 1080x1920")


def list_images(folder: str) -> list[str]:
    if not os.path.isdir(folder):
        die("مش لاقي مجلد الصور: " + folder)
    files = [
        os.path.join(folder, name)
        for name in sorted(os.listdir(folder))
        if os.path.splitext(name)[1].lower() in IMAGE_EXTS
    ]
    if not files:
        die("مفيش صور في المجلد: " + folder)
    return files


def prepare_images(files: list[str], size: tuple[int, int], workdir: str) -> list[str]:
    """نوحّد مقاس الصور قبل المونتاج — أسهل من معالجة مشاكل المقاسات في MoviePy."""
    try:
        from PIL import Image
    except ImportError:
        print("! Pillow مش متثبت، هنحاول نمونتاج بالصور زي ما هي.")
        return files

    prepared = []
    for index, path in enumerate(files):
        target = os.path.join(workdir, "frame_{:03d}.jpg".format(index))
        with Image.open(path) as source:
            image = source.convert("RGB")
            width, height = image.size
            scale = max(size[0] / width, size[1] / height)
            image = image.resize(
                (max(1, int(round(width * scale))), max(1, int(round(height * scale)))),
                Image.LANCZOS,
            )
            left = max(0, (image.size[0] - size[0]) // 2)
            top = max(0, (image.size[1] - size[1]) // 2)
            image = image.crop((left, top, left + size[0], top + size[1]))
            image.save(target, "JPEG", quality=92)
        prepared.append(target)
    return prepared


def cmd_assemble(args: argparse.Namespace) -> None:
    try:
        from moviepy import AudioFileClip, ImageClip, concatenate_videoclips
    except ImportError:
        die('moviepy مش متثبت. اكتب: pip install "moviepy>=2.0"')

    files = list_images(args.images)
    if not os.path.isfile(args.audio):
        die("مش لاقي ملف الصوت: " + args.audio)

    size = parse_size(args.size)
    workdir = tempfile.mkdtemp(prefix="frames_")
    prepared = prepare_images(files, size, workdir)

    audio = AudioFileClip(args.audio)
    total = float(audio.duration or 0)
    if total <= 0:
        die("ملف الصوت مدته صفر. اتأكد إن فيه كلام.")

    per_image = args.per_image if args.per_image else total / len(prepared)
    print("عدد الصور: {} — مدة الصوت: {:.1f} ثانية — كل صورة: {:.1f} ثانية".format(len(prepared), total, per_image))

    clips = [ImageClip(path).with_duration(per_image) for path in prepared]
    video = concatenate_videoclips(clips, method="compose").with_audio(audio)

    kwargs = dict(fps=args.fps, codec="libx264", audio_codec="aac")
    if args.preset:
        kwargs["preset"] = args.preset
    video.write_videofile(args.out, **kwargs)

    for path in prepared:
        try:
            os.remove(path)
        except OSError:
            pass
    try:
        os.rmdir(workdir)
    except OSError:
        pass

    ok("الفيديو جاهز: " + args.out)


def cmd_cut(args: argparse.Namespace) -> None:
    exe = shutil.which("auto-editor")
    if not exe:
        die("auto-editor مش متثبت. اكتب: pip install auto-editor")
    if not os.path.isfile(args.input):
        die("مش لاقي الملف: " + args.input)

    cmd = [exe, args.input]
    if args.output:
        # بعض نسخ auto-editor القديمة مفيهاش --output، فبنسأل الأداة نفسها الأول
        try:
            help_text = subprocess.run(
                [exe, "--help"], capture_output=True, text=True, timeout=30
            ).stdout
        except Exception:
            help_text = ""
        if "--output" in help_text:
            cmd += ["--output", args.output]
        else:
            print("! النسخة اللي عندك مفيهاش --output. الملف هيطلع جنب الأصلي بلاحقة زيادة.")
    else:
        print("! من غير --output، auto-editor بيحفظ الملف جنب الأصلي بلاحقة زيادة.")
    run(cmd)
    ok("القص خلص.")


def cmd_compress(args: argparse.Namespace) -> None:
    if not shutil.which("ffmpeg"):
        die("FFmpeg مش موجود. نزّله من https://ffmpeg.org/download.html")
    if not os.path.isfile(args.input):
        die("مش لاقي الملف: " + args.input)

    run([
        "ffmpeg", "-y", "-i", args.input,
        "-c:v", "libx264", "-crf", str(args.crf), "-preset", "medium",
        "-c:a", "aac", "-b:a", "192k",
        args.output,
    ])
    ok("الفيديو اتصغّر: " + args.output)


def main() -> None:
    parser = argparse.ArgumentParser(description="مونتاج وقص وضغط — بأدوات مجانية.")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("assemble", help="ركّب صور على صوت وطلع فيديو")
    p.add_argument("--images", default="images_ready")
    p.add_argument("--audio", required=True)
    p.add_argument("--out", default="video.mp4")
    p.add_argument("--size", default="1080x1920")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--per-image", type=float, default=None, help="مدة كل صورة بالثواني (افتراضي: الصوت مقسوم على الصور)")
    p.add_argument("--preset", default=None, help="ultrafast / fast / medium / slow")
    p.set_defaults(func=cmd_assemble)

    p = sub.add_parser("cut", help="قص الصمت أوتوماتيك بـ auto-editor")
    p.add_argument("--input", required=True)
    p.add_argument("--output", default=None)
    p.set_defaults(func=cmd_cut)

    p = sub.add_parser("compress", help="اضغط الفيديو بحجم أقل")
    p.add_argument("--input", required=True)
    p.add_argument("--output", default="compressed.mp4")
    p.add_argument("--crf", type=int, default=23, help="23 متوازن، 18 جودة أعلى وحجم أكبر")
    p.set_defaults(func=cmd_compress)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
