#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01_voice_over.py — الصوت: تحويل النص لفويس أوفر + تنظيف + دمج موسيقى.

أمثلة:
  python 01_voice_over.py download --voice ar_JO-kareem-medium
  python 01_voice_over.py tts script.txt -o voice.wav --voice ar_JO-kareem-medium
  python 01_voice_over.py clean voice.wav -o voice_clean.wav
  python 01_voice_over.py mix voice_clean.wav -m music.mp3 -o final_audio.wav --music-volume 0.15
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys

# سلسلة تنظيف الصوت: قطع الترددات الواطية، تشيل جزء من الدوشة، وتظبط المستوى على -16 LUFS
CLEAN_FILTER = "highpass=f=90,lowpass=f=12000,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11"


def die(msg: str) -> None:
    print("\n✗ " + msg + "\n")
    sys.exit(1)


def ok(msg: str) -> None:
    print("\n✓ " + msg + "\n")


def have(binary: str) -> bool:
    return shutil.which(binary) is not None


def run(cmd: list[str], cwd: str | None = None) -> None:
    print("$ " + " ".join(cmd))
    try:
        result = subprocess.run(cmd, cwd=cwd)
    except FileNotFoundError:
        die("مش لاقي الأمر: " + cmd[0] + ". اتأكد إنه متثبت ومضاف على PATH.")
    if result.returncode != 0:
        die("الأمر فشل (كود " + str(result.returncode) + "). شوف الرسالة اللي فوق.")


def need_ffmpeg() -> None:
    if not have("ffmpeg"):
        die("FFmpeg مش موجود. نزّله من https://ffmpeg.org/download.html وحطه على PATH.")


def cmd_download(args: argparse.Namespace) -> None:
    print("هننزّل الصوت: " + args.voice + " (مرة واحدة بس)")
    run([sys.executable, "-m", "piper_tts.download_voices", args.voice])
    ok("الصوت اتنزّل. تقدر تستخدمه دلوقتي.")


def cmd_tts(args: argparse.Namespace) -> None:
    if not os.path.isfile(args.text):
        die("مش لاقي ملف النص: " + args.text)

    probe = subprocess.run([sys.executable, "-c", "import piper_tts"], capture_output=True)
    if probe.returncode != 0:
        die("Piper مش متثبت. اكتب: pip install piper-tts")

    if os.path.getsize(args.text) == 0:
        die("ملف النص فاضي: " + args.text)

    out_dir = os.path.dirname(os.path.abspath(args.output))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    run([
        sys.executable, "-m", "piper_tts",
        "-m", args.voice,
        "-f", args.output,
        "--input-file", args.text,
    ])
    ok("الصوت جاهز: " + args.output)


def cmd_clean(args: argparse.Namespace) -> None:
    need_ffmpeg()
    if not os.path.isfile(args.input):
        die("مش لاقي الملف: " + args.input)

    filters = args.filter or CLEAN_FILTER
    cmd = ["ffmpeg", "-y", "-i", args.input, "-af", filters, "-ar", str(args.sample_rate)]
    if args.mono:
        cmd += ["-ac", "1"]
    cmd.append(args.output)
    run(cmd)
    ok("الصوت اتنضّف: " + args.output)


def cmd_mix(args: argparse.Namespace) -> None:
    need_ffmpeg()
    for path in (args.voice, args.music):
        if not os.path.isfile(path):
            die("مش لاقي الملف: " + path)

    graph = (
        "[1:a]volume=" + str(args.music_volume) + "[m];"
        "[0:a][m]amix=inputs=2:duration=first:dropout_transition=2"
    )
    run([
        "ffmpeg", "-y",
        "-i", args.voice,
        "-i", args.music,
        "-filter_complex", graph,
        args.output,
    ])
    ok("الصوت النهائي جاهز: " + args.output)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="فويس أوفر وتنظيف صوت — كله بأدوات مجانية."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("download", help="نزّل صوت Piper (مرة واحدة)")
    p.add_argument("--voice", default="ar_JO-kareem-medium")
    p.set_defaults(func=cmd_download)

    p = sub.add_parser("tts", help="حوّل ملف نص لصوت")
    p.add_argument("text", help="ملف النص (UTF-8)")
    p.add_argument("-o", "--output", default="voice.wav")
    p.add_argument("--voice", default="ar_JO-kareem-medium")
    p.set_defaults(func=cmd_tts)

    p = sub.add_parser("clean", help="نظّف الصوت وظبط مستواه")
    p.add_argument("input")
    p.add_argument("-o", "--output", default="voice_clean.wav")
    p.add_argument("--filter", default=None, help="سلسلة FFmpeg مخصّصة بدل الافتراضية")
    p.add_argument("--sample-rate", type=int, default=48000)
    p.add_argument("--mono", action="store_true", help="حوّله قناة واحدة (أخف للفويس أوفر)")
    p.set_defaults(func=cmd_clean)

    p = sub.add_parser("mix", help="دمج الفويس أوفر مع موسيقى خلفية")
    p.add_argument("voice")
    p.add_argument("-m", "--music", required=True)
    p.add_argument("-o", "--output", default="audio_mixed.wav")
    p.add_argument("--music-volume", type=float, default=0.15, help="مستوى الموسيقى (0.15 = هادية)")
    p.set_defaults(func=cmd_mix)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
