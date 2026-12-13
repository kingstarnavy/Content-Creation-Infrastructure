#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02_subtitles.py — السب تايتلز: تفريغ الصوت، الترجمة، والحرق في الفيديو.

أمثلة:
  python 02_subtitles.py make voice_clean.wav --lang ar --model small -o subs.srt
  python 02_subtitles.py translate subs.srt --from ar --to en -o subs_en.srt
  python 02_subtitles.py burn --video video.mp4 --srt subs.srt -o final.mp4
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys

DEFAULT_STYLE = (
    "FontName=Arial,FontSize=20,PrimaryColour=&H00FFFFFF,"
    "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,"
    "Alignment=2,MarginL=25,MarginR=25,MarginV=45"
)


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


def srt_time(seconds: float) -> str:
    if seconds < 0:
        seconds = 0
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis == 1000:
        millis = 0
        secs += 1
        if secs == 60:
            secs = 0
            minutes += 1
    return "{:02d}:{:02d}:{:02d},{:03d}".format(hours, minutes, secs, millis)


def cmd_make(args: argparse.Namespace) -> None:
    if not os.path.isfile(args.audio):
        die("مش لاقي ملف الصوت: " + args.audio)
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        die("faster-whisper مش متثبت. اكتب: pip install faster-whisper")

    print("بنحمّل موديل " + args.model + " (أول مرة بس بينزّل، بعدها بيشتغل أوفلاين)...")
    model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)

    language = None if args.lang in ("auto", "") else args.lang
    segments, info = model.transcribe(
        args.audio,
        language=language,
        vad_filter=True,
        beam_size=5,
    )

    print("اللغة اللي اتعرّف عليها: " + str(info.language) + " (ثقة " + format(info.language_probability, ".2f") + ")")

    blocks = []
    plain = []
    for index, segment in enumerate(segments, start=1):
        text = segment.text.strip()
        if not text:
            continue
        blocks.append(
            str(index) + "\n" + srt_time(segment.start) + " --> " + srt_time(segment.end) + "\n" + text + "\n"
        )
        plain.append(text)

    if not blocks:
        die("مفيش كلام اتفرّغ. اتأكد إن الملف فيه صوت واضح.")

    with open(args.output, "w", encoding="utf-8") as handle:
        handle.write("\n".join(blocks))

    txt_path = os.path.splitext(args.output)[0] + ".txt"
    with open(txt_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(plain))

    ok("السب تايتلز جاهزة: " + args.output + "\n  والنص العادي: " + txt_path)


def read_srt(path: str) -> list[tuple[str, str]]:
    with open(path, "r", encoding="utf-8-sig") as handle:
        content = handle.read().replace("\r\n", "\n")
    cues = []
    for block in re.split(r"\n\s*\n", content.strip()):
        lines = [line for line in block.split("\n") if line.strip()]
        if not lines:
            continue
        timing_index = next((i for i, line in enumerate(lines) if "-->" in line), None)
        if timing_index is None:
            continue
        timing = lines[timing_index]
        text = " ".join(lines[timing_index + 1:]).strip()
        if text:
            cues.append((timing, text))
    return cues


def cmd_translate(args: argparse.Namespace) -> None:
    if not os.path.isfile(args.srt):
        die("مش لاقي ملف السب تايتلز: " + args.srt)
    try:
        from argostranslate import translate as argos_translate
    except ImportError:
        die("argostranslate مش متثبت. اكتب: pip install argostranslate")

    cues = read_srt(args.srt)
    if not cues:
        die("ملف السب تايتلز فاضي أو مش مقروء: " + args.srt)

    print("بنترجم " + str(len(cues)) + " سطر من " + args.source + " لـ " + args.target + "...")
    blocks = []
    for index, (timing, text) in enumerate(cues, start=1):
        try:
            translated = argos_translate.translate(text, args.source, args.target)
        except Exception as error:  # noqa: BLE001
            die(
                "الترجمة وقفت. غالباً حزمة اللغة مش متثبتة. جرّب:\n"
                "  argospm install translate-" + args.source + "_" + args.target + "\n"
                "التفاصيل: " + str(error)
            )
        blocks.append(str(index) + "\n" + timing + "\n" + translated.strip() + "\n")

    with open(args.output, "w", encoding="utf-8") as handle:
        handle.write("\n".join(blocks))
    ok("الترجمة جاهزة: " + args.output)


def cmd_burn(args: argparse.Namespace) -> None:
    if not shutil.which("ffmpeg"):
        die("FFmpeg مش موجود. نزّله من https://ffmpeg.org/download.html")
    for path in (args.video, args.srt):
        if not os.path.isfile(path):
            die("مش لاقي الملف: " + path)

    video = os.path.abspath(args.video)
    srt = os.path.abspath(args.srt)
    output = os.path.abspath(args.output)
    style = args.style or DEFAULT_STYLE

    # بنشتغل من مجلد السب تايتلز عشان مسارات الويندوز متكسرش فلتر FFmpeg
    workdir = os.path.dirname(srt)
    srt_name = os.path.basename(srt)
    vf = "subtitles=" + srt_name + ":force_style='" + style + "'"

    cmd = ["ffmpeg", "-y", "-i", video, "-vf", vf]
    if args.crf:
        cmd += ["-c:v", "libx264", "-crf", str(args.crf), "-preset", "medium"]
    cmd += ["-c:a", "copy", output]
    run(cmd, cwd=workdir)
    ok("الفيديو النهائي جاهز: " + output)


def main() -> None:
    parser = argparse.ArgumentParser(description="سب تايتلز: تفريغ وترجمة وحرق — بأدوات مجانية.")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("make", help="فرّغ الصوت لسب تايتلز")
    p.add_argument("audio")
    p.add_argument("-o", "--output", default="subs.srt")
    p.add_argument("--lang", default="ar", help="ar للعربي، auto للاكتشاف التلقائي")
    p.add_argument("--model", default="small", help="tiny / base / small / medium / large-v3")
    p.add_argument("--device", default="cpu", help="cpu أو cuda")
    p.add_argument("--compute-type", default="int8", help="int8 للـ CPU، float16 للـ GPU")
    p.set_defaults(func=cmd_make)

    p = sub.add_parser("translate", help="ترجم ملف سب تايتلز")
    p.add_argument("srt")
    p.add_argument("-o", "--output", default="subs_translated.srt")
    p.add_argument("--from", dest="source", default="ar")
    p.add_argument("--to", dest="target", default="en")
    p.set_defaults(func=cmd_translate)

    p = sub.add_parser("burn", help="احرق السب تايتلز في الفيديو")
    p.add_argument("--video", required=True)
    p.add_argument("--srt", required=True)
    p.add_argument("-o", "--output", default="final.mp4")
    p.add_argument("--style", default=None, help="ستايل libass (خط، حجم، لون)")
    p.add_argument("--crf", type=int, default=None, help="لو عايز تعيد ترميز الفيديو بجودة معينة")
    p.set_defaults(func=cmd_burn)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
