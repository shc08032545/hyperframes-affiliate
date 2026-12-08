#!/usr/bin/env python3
"""
HyperFrames Affiliate Studio v1.0 — Generic Zero-Timeout 3-Chunk Renderer & Finalizer
Usage:
  python3 engine/render_chunks.py <campaign_dir> --chunk 1|2|3
  python3 engine/render_chunks.py <campaign_dir> --finalize
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

FFMPEG = "/home/antigravity/.local/bin/ffmpeg" if os.path.exists("/home/antigravity/.local/bin/ffmpeg") else "ffmpeg"


def load_duration(cdir: Path) -> float:
    for cand in (cdir / "assets/audio/timeline.json", cdir / "assets/audio/aff01_timeline.json"):
        if cand.exists():
            return float(json.loads(cand.read_text(encoding="utf-8"))["duration"])
    html = (cdir / "index_master.html").read_text(encoding="utf-8") if (cdir / "index_master.html").exists() else (cdir / "index.html").read_text(encoding="utf-8")
    m = re.search(r'data-duration="([0-9.]+)"', html)
    return float(m.group(1)) if m else 30.0


def slice_bg_chunks(cdir: Path, dur: float, n_chunks: int = 3) -> list[tuple[int, float, float]]:
    bg = cdir / "assets/bg/bg_master.mp4"
    step = round(dur / n_chunks, 2)
    spans: list[tuple[int, float, float]] = []
    for i in range(1, n_chunks + 1):
        s = round((i - 1) * step, 2)
        e = round(dur, 2) if i == n_chunks else round(i * step, 2)
        out = cdir / f"assets/bg/bg_c{i:02d}.mp4"
        if not out.exists() or out.stat().st_size < 10_000:
            subprocess.run([
                FFMPEG, "-y", "-v", "error", "-ss", f"{s:.3f}", "-i", str(bg),
                "-t", f"{e - s:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                "-g", "15", "-pix_fmt", "yuv420p", "-an", str(out)
            ], check=True)
        spans.append((i, s, e))
    return spans


def render_chunk(cdir: Path, chunk_idx: int) -> None:
    dur = load_duration(cdir)
    spans = slice_bg_chunks(cdir, dur, 3)
    _, s, e = spans[chunk_idx - 1]
    cdur = e - s

    master_path = cdir / "index_master.html"
    if not master_path.exists():
        master_path.write_text((cdir / "index.html").read_text(encoding="utf-8"), encoding="utf-8")
    master_html = master_path.read_text(encoding="utf-8")
    patched = re.sub(
        r'<video id="bg-master"[^>]+></video>',
        f'<video id="bg-master" src="assets/bg/bg_c{chunk_idx:02d}.mp4" data-start="{s:.2f}" data-duration="{cdur:.2f}" muted playsinline preload="auto"></video>',
        master_html,
    )
    (cdir / "index.html").write_text(patched, encoding="utf-8")
    out = cdir / f"chunks/chunk_{chunk_idx:02d}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["PATH"] = f"/home/antigravity/.local/bin:{env.get('PATH', '')}"
    try:
        subprocess.run([
            "hyperframes", "render",
            "--start", f"{s:.2f}", "--end", f"{e:.2f}",
            "-f", "30", "-w", "1", "-q", "draft", "--video-frame-format=jpg",
            "--low-memory-mode", "--experimental-fast-capture=false",
            "-o", str(out),
        ], cwd=str(cdir), env=env, check=True)
    finally:
        (cdir / "index.html").write_text(master_html, encoding="utf-8")
    print(f"[CHUNK {chunk_idx}/3 OK] {out} ({out.stat().st_size // 1024} KB)", flush=True)


def finalize(cdir: Path, out_name: str | None = None) -> None:
    dur = load_duration(cdir)
    chunks_dir = cdir / "chunks"
    lst = chunks_dir / "concat_chunks.txt"
    lst.write_text("file 'chunk_01.mp4'\nfile 'chunk_02.mp4'\nfile 'chunk_03.mp4'\n", encoding="utf-8")

    audio_wav = next(cdir.glob("assets/audio/master*.wav"))
    cover_jpg = next(cdir.glob("assets/cover/cover*.jpg"))
    out_mp4 = cdir / "output" / (out_name or f"{cdir.name}_30s_final.mp4")
    out_mp4.parent.mkdir(parents=True, exist_ok=True)

    # NOTE: Never pass -shortest alongside 1-frame attached_pic JPEG! Lock exact -t duration.
    subprocess.run([
        FFMPEG, "-y", "-v", "error",
        "-f", "concat", "-safe", "0", "-i", str(lst),
        "-i", str(audio_wav),
        "-i", str(cover_jpg),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:v:0",
        "-vf:0", "eq=contrast=1.04:saturation=1.05:brightness=0.01,unsharp=5:5:0.4:5:5:0.0,format=yuv420p",
        "-c:v:0", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "3200k", "-bufsize", "6400k", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-c:v:1", "mjpeg", "-disposition:v:1", "attached_pic",
        "-t", f"{dur:.2f}", "-movflags", "+faststart",
        str(out_mp4),
    ], check=True)
    print(f"[FINAL MP4 OK] {out_mp4} ({out_mp4.stat().st_size / (1024 * 1024):.2f} MB)", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("campaign_dir")
    ap.add_argument("--chunk", type=int, choices=[1, 2, 3])
    ap.add_argument("--finalize", action="store_true")
    ap.add_argument("--out-name", default=None)
    args = ap.parse_args()
    cdir = Path(args.campaign_dir).resolve()
    if args.chunk:
        render_chunk(cdir, args.chunk)
    elif args.finalize:
        finalize(cdir, args.out_name)
    else:
        ap.error("Specify --chunk 1|2|3 or --finalize")


if __name__ == "__main__":
    main()
