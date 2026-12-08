#!/usr/bin/env python3
"""
HyperFrames Affiliate Studio v1.0 — Dedicated Commercial Pre-Render & Post-Render QA
Designed specifically for 30s affiliate product commercials (NOT documentary rules):
  - Enforces box-free borderless kinetic subtitles (.sub-tok + -webkit-text-stroke + bottom: 355px)
  - Blocks floating Top HUD bars (#top-hud, #scene-credit-pill, #top-bar-hud)
  - Blocks backdrop-filter and CSS transition (Chromium frame-capture bugs)
  - Enforces single <video id="bg-master"> track (<= 1 video element)
  - Allows real brand names, product sizes (M-5XL), and product/character continuity reuse!
  - Blocks medical/absolute prohibited claims unless explicitly verified
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

FFMPEG = "/home/antigravity/.local/bin/ffmpeg" if os.path.exists("/home/antigravity/.local/bin/ffmpeg") else "ffmpeg"
FFPROBE = "/home/antigravity/.local/bin/ffprobe" if os.path.exists("/home/antigravity/.local/bin/ffprobe") else "ffprobe"

BANNED_CLAIMS = [
    r"หายขาด",
    r"รักษาโรค",
    r"ขาวใน\s*\d+\s*วัน",
    r"ลดน้ำหนัก.*\d+\s*กิโล",
    r"ชัวร์\s*100%",
    r"ดีที่สุดในโลก",
]


def qa_pre_render(campaign_dir: str | Path) -> dict[str, Any]:
    cdir = Path(campaign_dir)
    html_path = cdir / "index.html"
    if not html_path.exists():
        return {"ok": False, "issues": [f"Missing {html_path}"]}

    html = html_path.read_text(encoding="utf-8")
    issues: list[str] = []
    warnings: list[str] = []

    # 1. Subtitle bottom lock (355px) + box-free stroke + .sub-tok kinetic check
    m_bot = re.search(r"#sub-wrap\s*\{[^}]*bottom\s*:\s*(\d+)px", html, re.S)
    bottom_px = int(m_bot.group(1)) if m_bot else -1
    if bottom_px != 355:
        issues.append(f"Subtitle #sub-wrap bottom must be locked at 355px (got {bottom_px}px)")

    if re.search(r"#sub-box\s*\{[^}]*background\s*:\s*(?!transparent|none)", html, re.S | re.I):
        issues.append("Forbidden subtitle background box detected (#sub-box)")
    if "-webkit-text-stroke" not in html:
        issues.append("Missing -webkit-text-stroke on floating borderless subtitles")
    if ".sub-tok" not in html:
        issues.append("Missing word-by-word kinetic .sub-tok subtitle class")

    # 2. Zero Top HUD bar
    for bad_id in ("#scene-credit-pill", "#top-hud", "#top-bar-hud"):
        if bad_id in html:
            issues.append(f"Forbidden floating Top HUD element detected: {bad_id}")

    # 3. Zero backdrop-filter & zero CSS transition
    if re.search(r"backdrop-filter\s*:", html, re.I):
        issues.append("Forbidden CSS backdrop-filter detected (causes Chromium capture artifacts)")
    style_blocks = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S | re.I))
    if re.search(r"(?<![-\w])transition\s*:", style_blocks, re.I):
        issues.append("Forbidden CSS transition detected (use deterministic GSAP timelines)")

    # 4. Single <video> background track check
    vid_count = len(re.findall(r"<video\b", html, re.I))
    if vid_count > 1:
        issues.append(f"Multiple <video> elements ({vid_count}) — merge into 1 bg_master.mp4 track")

    # 5. Prohibited absolute/medical claim safety scan
    for pat in BANNED_CLAIMS:
        if re.search(pat, html):
            issues.append(f"Prohibited unverified claim detected: /{pat}/")

    # 6. HyperFrames static lint check (best-effort)
    lint_errors = 0
    try:
        r = subprocess.run(["npx", "hyperframes", "lint", "."], cwd=str(cdir), capture_output=True, text=True, timeout=30)
        if r.returncode != 0 and "error" in (r.stdout + r.stderr).lower():
            lint_errors = 1
            warnings.append((r.stdout + r.stderr).strip()[:300])
    except Exception:
        pass

    return {
        "ok": len(issues) == 0,
        "subtitle_bottom_px": bottom_px,
        "video_elements": vid_count,
        "lint_errors": lint_errors,
        "issues": issues,
        "warnings": warnings,
    }


def qa_post_render(mp4_path: str | Path) -> dict[str, Any]:
    mp4 = Path(mp4_path)
    if not mp4.exists():
        return {"ok": False, "issues": [f"Missing MP4: {mp4}"]}

    issues: list[str] = []
    dec = subprocess.run([FFMPEG, "-v", "error", "-i", str(mp4), "-f", "null", "-"], capture_output=True, text=True)
    decode_errors = len([l for l in dec.stderr.splitlines() if l.strip()])
    if decode_errors > 0:
        issues.append(f"FFmpeg decode errors: {decode_errors}")

    pr = json.loads(subprocess.check_output([
        FFPROBE, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(mp4)
    ], text=True))
    v0 = next((s for s in pr["streams"] if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")), None)
    att = [s for s in pr["streams"] if s.get("disposition", {}).get("attached_pic") == 1]
    dur = float(pr["format"]["duration"])
    size_mb = round(mp4.stat().st_size / (1024 * 1024), 2)

    if not v0 or v0.get("width") != 1080 or v0.get("height") != 1920:
        issues.append(f"Expected 1080x1920 vertical video (got {v0.get('width') if v0 else None}x{v0.get('height') if v0 else None})")
    if dur < 22.0 or dur > 34.0:
        issues.append(f"Affiliate clip duration {dur:.2f}s outside target 22-34s window")
    if len(att) == 0:
        issues.append("Missing embedded 9:16 cover (attached_pic=1)")

    return {
        "ok": len(issues) == 0,
        "file": str(mp4),
        "size_mb": size_mb,
        "duration_sec": round(dur, 2),
        "resolution": f"{v0['width']}x{v0['height']}" if v0 else None,
        "attached_pic": len(att) > 0,
        "decode_errors": decode_errors,
        "issues": issues,
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: affiliate_qa.py <campaign_dir_or_mp4>")
        sys.exit(1)
    target = Path(sys.argv[1])
    res = qa_post_render(target) if target.suffix.lower() == ".mp4" else qa_pre_render(target)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(0 if res["ok"] else 1)
