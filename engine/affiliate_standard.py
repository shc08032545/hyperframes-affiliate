#!/usr/bin/env python3
"""
HyperFrames Affiliate Studio v1.0 — Single Source of Truth Visual & Motion Standard
Completely independent from hyperframes-studio (documentary system).

Locks commercial broadcast standards across every 30s (9:16, 30fps) affiliate campaign:
  - Font: Local @font-face 'Prompt' (600 / 700 / 800)
  - Subtitles: HARD-LOCKED bottom: 355px, BOX-FREE / BORDERLESS floating text, 56px ExtraBold,
    -webkit-text-stroke: 11px rgba(4,6,12,0.96), paint-order: stroke fill, word-by-word kinetic
    .sub-tok -> .sub-tok.on + gold .sub-tok.acc highlight (ZERO box, ZERO jumping!)
  - Zero floating Top HUD bar
  - Zero backdrop-filter / CSS transition (100% deterministic GSAP 30fps)
  - Reusable commercial UI components: Promo Burst, Color Swatches, X-Ray Macro Loupes,
    Size/Spec Spectrum Bar, Hero Checkmarks, and Safe-Zone CTA Pill (y <= 1385px)
"""
from __future__ import annotations

import json
from typing import Any

AFFILIATE_RENDER_CONFIG: dict[str, Any] = {
    "fps": 30,
    "width": 1080,
    "height": 1920,
    "target_duration_sec": 30.0,
    "chunk_count": 3,
    "workers": 1,
    "quality": "draft",
    "video_frame_format": "jpg",
    "low_memory_mode": True,
    "experimental_fast_capture": False,
    "x264_preset": "veryfast",
    "crf": 21,
    "maxrate_k": 3200,
    "subtitle_bottom_px": 355,
    "max_overlay_y_px": 1385,
    "target_lufs": -14.0,
    "default_character_id": "CHAR-HOST-01",
    "drive_parent_folder_id": "1DaX-ltIh5DHTt-qGrK3rRZxmdz-M5nXW",
}

AFFILIATE_BASE_CSS = """
@font-face {
  font-family: 'Prompt';
  src: url('assets/fonts/Prompt-SemiBold.ttf') format('truetype');
  font-weight: 600;
  font-style: normal;
}
@font-face {
  font-family: 'Prompt';
  src: url('assets/fonts/Prompt-Bold.ttf') format('truetype');
  font-weight: 700;
  font-style: normal;
}
@font-face {
  font-family: 'Prompt';
  src: url('assets/fonts/Prompt-ExtraBold.ttf') format('truetype');
  font-weight: 800;
  font-style: normal;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: #06090F;
  font-family: 'Prompt', sans-serif;
  color: #F8FAFC;
}
#root, #stage {
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: #06090F;
}
#cam-rig {
  position: absolute;
  inset: 0;
  width: 1080px;
  height: 1920px;
  transform-origin: 540px 960px;
}
#bg-master {
  position: absolute;
  inset: 0;
  width: 1080px;
  height: 1920px;
  object-fit: cover;
  z-index: 1;
}
#bg-vignette {
  position: absolute;
  inset: 0;
  z-index: 2;
  pointer-events: none;
  background:
    linear-gradient(180deg, rgba(5,9,16,0.48) 0%, rgba(5,9,16,0.08) 22%, rgba(5,9,16,0.10) 62%, rgba(5,9,16,0.86) 100%),
    radial-gradient(ellipse at 50% 44%, rgba(0,0,0,0) 48%, rgba(0,0,0,0.52) 100%);
}
.scene-layer {
  position: absolute;
  inset: 0;
  width: 1080px;
  height: 1920px;
  z-index: 10;
  visibility: hidden;
  opacity: 0;
  pointer-events: none;
}

/* BOX-FREE BORDERLESS KINETIC SUBTITLES (HARD-LOCKED bottom: 355px) */
#sub-wrap {
  position: absolute;
  left: 44px;
  right: 44px;
  bottom: 355px;
  z-index: 50;
  text-align: center;
  pointer-events: none;
  background: transparent;
  border: none;
}
#sub-line {
  display: inline-block;
  max-width: 992px;
  font-size: 56px;
  font-weight: 800;
  line-height: 1.30;
  color: #FFFDF8;
  background: transparent;
  border: none;
  -webkit-text-stroke: 11px rgba(4, 6, 12, 0.96);
  paint-order: stroke fill;
  text-shadow: 0 10px 28px rgba(0, 0, 0, 0.98);
}
.sub-tok {
  display: inline-block;
  margin: 0 9px;
  opacity: 0.42;
}
.sub-tok.on { opacity: 1; }
.sub-tok.acc { color: #FACC15; }

/* Commercial Reusable Components */
.promo-burst {
  background: #DC2626;
  border: 5px solid #FFFDF8;
  border-radius: 22px;
  padding: 16px 22px;
  text-align: center;
  box-shadow: 0 22px 48px rgba(0,0,0,0.85);
}
.cta-pill {
  background: linear-gradient(90deg, #DC2626 0%, #EA580C 100%);
  border: 4px solid #FFFDF8;
  border-radius: 999px;
  padding: 18px 28px;
  text-align: center;
  font-size: 38px;
  font-weight: 800;
  color: #FFFFFF;
  box-shadow: 0 20px 44px rgba(220, 38, 38, 0.65);
}
.xray-bar {
  position: absolute;
  left: 0;
  right: 0;
  height: 10px;
  background: linear-gradient(90deg, transparent, #38BDF8, #FFFFFF, #38BDF8, transparent);
  box-shadow: 0 0 26px #38BDF8, 0 0 55px #0284C7;
  z-index: 21;
  visibility: hidden;
  opacity: 0;
}
#film-burn {
  position: absolute;
  inset: 0;
  z-index: 26;
  pointer-events: none;
  opacity: 0;
  background: radial-gradient(circle at 50% 45%, #FFF7ED 0%, #FB923C 32%, #DC2626 68%, rgba(0,0,0,0) 100%);
  mix-blend-mode: screen;
}
"""

AFFILIATE_SUBTITLE_HTML = """<div id="sub-wrap"><div id="sub-line"></div></div>"""


def build_kinetic_subtitle_cues(
    subtitles: list[dict[str, Any]],
    accent_keywords: tuple[str, ...] = (),
) -> list[dict[str, Any]]:
    cues: list[dict[str, Any]] = []
    for item in subtitles:
        txt = str(item.get("text") or "").strip()
        if not txt:
            continue
        start = round(float(item["start"]), 3)
        end = round(float(item["end"]), 3)
        dur = max(0.15, end - start)
        words = [w for w in txt.split() if w] or [txt]
        total_chars = max(1, sum(len(w) for w in words))
        cursor = start
        tokens = []
        for idx, w in enumerate(words):
            w_dur = dur * (len(w) / total_chars)
            w_end = end if idx == len(words) - 1 else round(cursor + w_dur, 3)
            tokens.append({
                "w": w,
                "s": round(cursor, 3),
                "e": w_end,
                "a": any(k in w for k in accent_keywords),
            })
            cursor = w_end
        cues.append({"start": start, "end": end, "text": txt, "tokens": tokens})
    return cues


def build_kinetic_subtitle_js(cues: list[dict[str, Any]]) -> str:
    cues_json = json.dumps(cues, ensure_ascii=False)
    return f"""
const SUBS = {cues_json};
const subLineEl = document.getElementById("sub-line");
function renderStandardSubtitles(t) {{
  if (!subLineEl) return;
  let active = null;
  for (let i = 0; i < SUBS.length; i++) {{
    if (t >= SUBS[i].start - 0.03 && t <= SUBS[i].end + 0.12) {{
      active = SUBS[i];
      break;
    }}
  }}
  if (!active) {{ subLineEl.innerHTML = ""; return; }}
  let html = "";
  for (let j = 0; j < active.tokens.length; j++) {{
    const tk = active.tokens[j];
    const on = t >= tk.s - 0.02 ? " on" : "";
    const acc = tk.a ? " acc" : "";
    html += '<span class="sub-tok' + on + acc + '">' + tk.w + '</span>';
  }}
  subLineEl.innerHTML = html;
}}
"""
