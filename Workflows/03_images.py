#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03_images.py — الصور: شيل الخلفية وتجهيز الصور للفيديو.

أمثلة:
  python 03_images.py bg --input-dir images --output-dir images_nobg
  python 03_images.py batch --input-dir images --output-dir images_ready --size 1080x1920
  python 03_images.py batch --input-dir images --output-dir out --size 1080x1920 --watermark "@حسابك"
"""

from __future__ import annotations

import argparse
import os
import sys

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}


def die(msg: str) -> None:
    print("\n✗ " + msg + "\n")
    sys.exit(1)


def ok(msg: str) -> None:
    print("\n✓ " + msg + "\n")


def list_images(folder: str) -> list[str]:
    if not os.path.isdir(folder):
        die("مش لاقي المجلد: " + folder)
    files = [
        os.path.join(folder, name)
        for name in sorted(os.listdir(folder))
        if os.path.splitext(name)[1].lower() in IMAGE_EXTS
    ]
    if not files:
        die("مفيش صور في المجلد: " + folder)
    return files


def parse_size(value: str) -> tuple[int, int]:
    try:
        width, height = value.lower().split("x")
        return int(width), int(height)
    except Exception:
        die("المقاس لازم يبقى بالشكل ده: 1080x1920")


def load_font(size: int):
    from PIL import ImageFont

    for candidate in (
        "arial.ttf",
        "Arial.ttf",
        "arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ):
        try:
            return ImageFont.truetype(candidate, size)
        except Exception:
            continue
    return ImageFont.load_default()


def fit_cover(image, size: tuple[int, int]):
    from PIL import Image

    target_width, target_height = size
    width, height = image.size
    scale = max(target_width / width, target_height / height)
    new_size = (max(1, int(round(width * scale))), max(1, int(round(height * scale))))
    image = image.resize(new_size, Image.LANCZOS)
    left = max(0, (image.size[0] - target_width) // 2)
    top = max(0, (image.size[1] - target_height) // 2)
    return image.crop((left, top, left + target_width, top + target_height))


def cmd_bg(args: argparse.Namespace) -> None:
    try:
        from rembg import remove
    except ImportError:
        die("rembg مش متثبت. اكتب: pip install rembg")

    files = list_images(args.input_dir)
    os.makedirs(args.output_dir, exist_ok=True)

    for path in files:
        name = os.path.splitext(os.path.basename(path))[0] + ".png"
        target = os.path.join(args.output_dir, name)
        print("بنشيل خلفية: " + os.path.basename(path))
        with open(path, "rb") as handle:
            data = handle.read()
        result = remove(data)
        with open(target, "wb") as handle:
            handle.write(result)

    ok("خلصنا " + str(len(files)) + " صورة. الخلفيات اتشالت في: " + args.output_dir)


def cmd_batch(args: argparse.Namespace) -> None:
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        die("Pillow مش متثبت. اكتب: pip install pillow")

    size = parse_size(args.size)
    files = list_images(args.input_dir)
    os.makedirs(args.output_dir, exist_ok=True)

    font = None
    if args.watermark:
        font = load_font(max(18, size[0] // 28))

    for path in files:
        name = os.path.splitext(os.path.basename(path))[0] + ".jpg"
        target = os.path.join(args.output_dir, name)
        with Image.open(path) as source:
            image = source.convert("RGB")
            image = fit_cover(image, size)

            if args.watermark:
                draw = ImageDraw.Draw(image)
                text = args.watermark
                box = draw.textbbox((0, 0), text, font=font)
                text_width = box[2] - box[0]
                text_height = box[3] - box[1]
                margin = max(16, size[0] // 40)
                position = (size[0] - text_width - margin, size[1] - text_height - margin * 2)
                draw.text((position[0] + 2, position[1] + 2), text, font=font, fill=(0, 0, 0))
                draw.text(position, text, font=font, fill=(255, 255, 255))

            image.save(target, "JPEG", quality=args.quality, optimize=True)
        print("اتجهزت: " + name)

    ok("خلصنا " + str(len(files)) + " صورة. جاهزة في: " + args.output_dir)


def main() -> None:
    parser = argparse.ArgumentParser(description="شيل خلفية وتجهيز صور — بأدوات مجانية.")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("bg", help="شيل خلفية كل صور مجلد")
    p.add_argument("--input-dir", default="images")
    p.add_argument("--output-dir", default="images_nobg")
    p.set_defaults(func=cmd_bg)

    p = sub.add_parser("batch", help="قص وتصغير وكتابة على كل صور مجلد")
    p.add_argument("--input-dir", default="images")
    p.add_argument("--output-dir", default="images_ready")
    p.add_argument("--size", default="1080x1920")
    p.add_argument("--watermark", default=None, help="نص يتكتب أسفل يمين الصورة")
    p.add_argument("--quality", type=int, default=90)
    p.set_defaults(func=cmd_batch)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
