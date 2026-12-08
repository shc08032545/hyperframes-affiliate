#!/usr/bin/env python3
import os, re, subprocess, sys
from pathlib import Path

PROJ = Path("/home/antigravity/shc08032545/hyperframes-studio/aff01_zenox_cargo_1buy1")
CHUNKS = {
    1: (0.00, 9.60),
    2: (9.60, 19.20),
    3: (19.20, 28.80),
}
idx = int(sys.argv[1])
s, e = CHUNKS[idx]
dur = e - s
master_html = (PROJ / "index_master.html").read_text(encoding="utf-8")
patched = re.sub(
    r'<video id="bg-master"[^>]+></video>',
    f'<video id="bg-master" src="assets/bg/bg_c{idx:02d}.mp4" data-start="{s:.2f}" data-duration="{dur:.2f}" muted playsinline preload="auto"></video>',
    master_html,
)
(PROJ / "index.html").write_text(patched, encoding="utf-8")
env = os.environ.copy()
env["PATH"] = f"/home/antigravity/.local/bin:{env.get('PATH', '')}"
out = PROJ / f"chunks/chunk_{idx:02d}.mp4"
out.parent.mkdir(parents=True, exist_ok=True)
try:
    subprocess.run([
        "hyperframes", "render",
        "--start", f"{s:.2f}", "--end", f"{e:.2f}",
        "-f", "30", "-w", "1", "-q", "draft", "--video-frame-format=jpg",
        "--low-memory-mode", "--experimental-fast-capture=false",
        "-o", str(out),
    ], cwd=str(PROJ), env=env, check=True)
finally:
    (PROJ / "index.html").write_text(master_html, encoding="utf-8")
print(f"CHUNK {idx}/3 COMPLETE -> {out} ({out.stat().st_size//1024} KB)", flush=True)
