#!/usr/bin/env python3
"""
AFF.01 — ZENOX กางเกงคาร์โก้ขายาวผู้ชาย ซื้อ 1 แถม 1 (30s 9:16 30fps Motion Infographic Commercial)
Built strictly on HyperFrames Studio v12.1 Unified Standard:
  - Imports STANDARD_BASE_CSS, STANDARD_SUBTITLE_HTML, build_kinetic_subtitle_cues, build_kinetic_subtitle_js
    from v12_engine/episode_standard.py (Single Source of Truth!)
  - Box-free borderless 56px Prompt ExtraBold subtitles pinned at bottom: 355px with -webkit-text-stroke: 11px
    and word-by-word kinetic .sub-tok / .sub-tok.acc highlights (ZERO box, ZERO jumping!)
  - ZERO floating Top HUD bar
  - ZERO backdrop-filter, ZERO CSS transition (100% deterministic GSAP 30fps)
  - Single <video id="bg-master"> background track + 100% REAL product cutouts & macro loupes!
  - All product diagrams & cards cleanly stay inside y <= 1380px (above subtitles at bottom: 355px)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, "/home/antigravity/shc08032545/hyperframes-studio/v12_engine")
sys.path.insert(0, "/home/antigravity/shc08032545/hyperframes-studio/v9_engine")

import episode_standard as std

PROJ_DIR = Path("/home/antigravity/shc08032545/hyperframes-studio/aff01_zenox_cargo_1buy1")
TIMELINE_PATH = PROJ_DIR / "assets" / "audio" / "aff01_timeline.json"
OUT_HTML = PROJ_DIR / "index.html"

ACCENT_KEYWORDS = (
    "1", "2", "3", "ซื้อ", "แถม", "สองตัว", "สีดำ", "เขียวขี้ม้า", "เทาเข้ม",
    "ตรงปก", "เอวยางยืด", "เชือกรูด", "กระเป๋า", "ขาจั๊ม", "เกาหลี",
    "ไซส์ใหญ่", "เอ็ม", "ห้าเอ็กซ์แอล", "ตะกร้า", "สุดคุ้ม",
)


def build_html() -> None:
    tl = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
    dur = float(tl["duration"])
    lines = tl["lines"]
    subs = tl["subtitles"]

    # Map exact scene timestamps dynamically to the aligned Thai voiceover lines!
    t0 = 0.0
    t1 = float(lines[1]["start"])  # 3 Colors reveal
    t2 = float(lines[2]["start"])  # Feature 1: Waist + Drawstring
    t3 = float(lines[3]["start"])  # Feature 2: Cargo Flap + Zip Pockets
    t4 = float(lines[4]["start"])  # Feature 3: Elastic Jogger Cuff
    t5 = float(lines[5]["start"])  # Size Spectrum M - 5XL
    t6 = float(lines[6]["start"])  # Hero 1+1 Offer + CTA

    cues = std.build_kinetic_subtitle_cues(subs, accent_keywords=ACCENT_KEYWORDS)
    sub_js = std.build_kinetic_subtitle_js(cues)

    custom_css = """
/* === AFF.01 COMMERCIAL MOTION INFOGRAPHIC LAYERS (ZERO backdrop-filter, ZERO transition!) === */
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

/* Subtle top brand emblem inside safe visual frame (NOT a floating HUD pill!) */
.brand-mark {
  position: absolute;
  top: 78px;
  left: 305px;
  transform: translateX(-50%);
  width: 112px;
  height: auto;
  opacity: 0.94;
  filter: drop-shadow(0 6px 18px rgba(0,0,0,0.85));
}

/* === SCENE 1: HOOK (0 -> t1) — Real Model Lookbook + Kinetic 1+1 Stamp === */
.hook-card {
  position: absolute;
  top: 235px;
  left: 72px;
  width: 470px;
  height: 920px;
  background: #F8F5EE;
  padding: 14px 14px 54px 14px;
  border-radius: 14px;
  box-shadow: 0 28px 64px rgba(0,0,0,0.82);
  transform: rotate(-2.5deg);
}
.hook-card img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 8px;
}
.hook-card-cap {
  position: absolute;
  left: 14px;
  right: 14px;
  bottom: 12px;
  text-align: center;
  font-size: 24px;
  font-weight: 800;
  color: #111827;
}
.hook-black-cut {
  position: absolute;
  top: 320px;
  right: 26px;
  width: 505px;
  height: auto;
  filter: drop-shadow(0 28px 46px rgba(0,0,0,0.92));
}
.promo-burst {
  position: absolute;
  top: 168px;
  right: 54px;
  width: 460px;
  background: #DC2626;
  border: 5px solid #FFFDF8;
  border-radius: 22px;
  padding: 16px 22px;
  text-align: center;
  box-shadow: 0 22px 48px rgba(0,0,0,0.85);
  transform: rotate(3deg);
}
.promo-burst-kicker {
  font-size: 28px;
  font-weight: 800;
  color: #FEF08A;
  letter-spacing: 1px;
}
.promo-burst-big {
  font-size: 74px;
  font-weight: 800;
  line-height: 1.05;
  color: #FFFFFF;
  text-shadow: 0 6px 14px rgba(0,0,0,0.45);
}
.promo-burst-sub {
  margin-top: 4px;
  font-size: 28px;
  font-weight: 700;
  color: #FFFDF8;
  background: #991B1B;
  border-radius: 10px;
  padding: 4px 12px;
  display: inline-block;
}
.hook-badge-strip {
  position: absolute;
  top: 1200px;
  left: 72px;
  right: 72px;
  display: flex;
  justify-content: space-between;
  gap: 16px;
}
.h-chip {
  flex: 1;
  background: rgba(12, 18, 30, 0.92);
  border: 2px solid rgba(250, 204, 21, 0.65);
  border-radius: 14px;
  padding: 14px 12px;
  text-align: center;
  font-size: 28px;
  font-weight: 800;
  color: #FFFDF8;
}
.h-chip span { color: #FACC15; }

/* === SCENE 2: 3-COLOR LINEUP REVEAL (t1 -> t2) === */
.s2-head {
  position: absolute;
  top: 155px;
  left: 60px;
  right: 60px;
  text-align: center;
}
.s2-kicker {
  display: inline-block;
  background: #FACC15;
  color: #0F172A;
  font-size: 30px;
  font-weight: 800;
  padding: 8px 28px;
  border-radius: 999px;
  margin-bottom: 12px;
}
.s2-title {
  font-size: 64px;
  font-weight: 800;
  color: #FFFDF8;
  -webkit-text-stroke: 8px rgba(4,6,12,0.92);
  paint-order: stroke fill;
}
.s2-lineup {
  position: absolute;
  top: 345px;
  left: 50%;
  transform: translateX(-50%);
  width: 780px;
  height: auto;
  filter: drop-shadow(0 30px 55px rgba(0,0,0,0.9));
}
.swatch-row {
  position: absolute;
  top: 1215px;
  left: 64px;
  right: 64px;
  display: flex;
  justify-content: space-between;
  gap: 20px;
}
.swatch-card {
  flex: 1;
  background: rgba(10, 15, 25, 0.92);
  border: 3px solid rgba(148, 163, 184, 0.45);
  border-radius: 18px;
  padding: 16px 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
}
.swatch-card.active {
  border-color: #FACC15;
  background: rgba(30, 41, 59, 0.96);
}
.swatch-dot {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  border: 3px solid #FFFFFF;
  flex-shrink: 0;
}
.swatch-name {
  font-size: 30px;
  font-weight: 800;
  color: #FFFDF8;
}

/* === SCENE 3: X-RAY TECHNICAL FEATURE BREAKDOWN (t2 -> t5) === */
.s3-title-bar {
  position: absolute;
  top: 145px;
  left: 60px;
  right: 60px;
  text-align: center;
}
.s3-kicker {
  display: inline-block;
  background: rgba(250, 204, 21, 0.16);
  border: 2px solid #FACC15;
  color: #FACC15;
  font-size: 26px;
  font-weight: 800;
  padding: 6px 24px;
  border-radius: 999px;
}
.s3-main-title {
  margin-top: 8px;
  font-size: 54px;
  font-weight: 800;
  color: #FFFDF8;
  -webkit-text-stroke: 7px rgba(4,6,12,0.92);
  paint-order: stroke fill;
}
.xray-pants {
  position: absolute;
  top: 300px;
  left: 55px;
  width: 530px;
  height: auto;
  filter: drop-shadow(0 28px 50px rgba(0,0,0,0.92));
  z-index: 12;
}
.xray-svg {
  position: absolute;
  inset: 0;
  width: 1080px;
  height: 1920px;
  z-index: 14;
}
.loupe-box {
  position: absolute;
  right: 52px;
  width: 420px;
  background: rgba(9, 14, 24, 0.95);
  border: 3px solid #FACC15;
  border-radius: 22px;
  padding: 18px;
  box-shadow: 0 24px 55px rgba(0,0,0,0.85);
  z-index: 15;
  visibility: hidden;
  opacity: 0;
}
.loupe-img-wrap {
  width: 240px;
  height: 240px;
  margin: 0 auto 14px auto;
  border-radius: 50%;
  overflow: hidden;
  border: 5px solid #FACC15;
  box-shadow: 0 10px 26px rgba(0,0,0,0.75);
}
.loupe-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.loupe-num {
  display: inline-block;
  background: #DC2626;
  color: #FFFFFF;
  font-size: 22px;
  font-weight: 800;
  padding: 4px 14px;
  border-radius: 8px;
  margin-bottom: 6px;
}
.loupe-head {
  font-size: 34px;
  font-weight: 800;
  color: #FACC15;
  line-height: 1.22;
}
.loupe-desc {
  margin-top: 6px;
  font-size: 25px;
  font-weight: 700;
  color: #E2E8F0;
  line-height: 1.32;
}

/* === SCENE 4: SIZE SPECTRUM M -> 5XL + FIT LOOKBOOK (t5 -> t6) === */
.size-stage {
  position: absolute;
  top: 170px;
  left: 56px;
  right: 56px;
}
.size-banner {
  background: rgba(10, 16, 28, 0.94);
  border: 3px solid #FACC15;
  border-radius: 24px;
  padding: 28px 28px 30px 28px;
  text-align: center;
  box-shadow: 0 24px 56px rgba(0,0,0,0.85);
}
.size-kicker {
  font-size: 30px;
  font-weight: 800;
  color: #FCA5A5;
}
.size-big {
  font-size: 98px;
  font-weight: 800;
  line-height: 1.05;
  color: #FACC15;
  margin: 4px 0 18px 0;
}
.size-pills {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 18px;
}
.sz-pill {
  flex: 1;
  padding: 14px 4px;
  border-radius: 12px;
  background: #1E293B;
  border: 2px solid #475569;
  font-size: 30px;
  font-weight: 800;
  color: #CBD5E1;
}
.sz-pill.lit {
  background: #FACC15;
  border-color: #FFFDF8;
  color: #0F172A;
}
.size-meter-track {
  width: 100%;
  height: 22px;
  background: #1E293B;
  border-radius: 999px;
  overflow: hidden;
}
.size-meter-fill {
  height: 100%;
  width: 0%;
  background: linear-gradient(90deg, #38BDF8 0%, #FACC15 65%, #EF4444 100%);
  border-radius: 999px;
}
.fit-split {
  position: absolute;
  top: 640px;
  left: 56px;
  right: 56px;
  height: 690px;
  display: flex;
  gap: 24px;
  align-items: center;
}
.fit-model-frame {
  width: 440px;
  height: 670px;
  background: #F8F5EE;
  padding: 12px 12px 48px 12px;
  border-radius: 14px;
  box-shadow: 0 24px 50px rgba(0,0,0,0.82);
  flex-shrink: 0;
  position: relative;
}
.fit-model-frame img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 8px;
}
.fit-cap {
  position: absolute;
  left: 12px;
  right: 12px;
  bottom: 10px;
  text-align: center;
  font-size: 24px;
  font-weight: 800;
  color: #0F172A;
}
.fit-points {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 20px;
}
.fit-point-card {
  background: rgba(12, 18, 30, 0.94);
  border-left: 10px solid #FACC15;
  border-radius: 16px;
  padding: 20px 22px;
  box-shadow: 0 14px 32px rgba(0,0,0,0.65);
}
.fp-title {
  font-size: 32px;
  font-weight: 800;
  color: #FACC15;
}
.fp-sub {
  margin-top: 4px;
  font-size: 25px;
  font-weight: 700;
  color: #F1F5F9;
}

/* === SCENE 5: 1+1 HERO FINALE + BASKET CTA (t6 -> end) === */
.hero-header {
  position: absolute;
  top: 145px;
  left: 50px;
  right: 50px;
  text-align: center;
}
.hero-logo {
  width: 108px;
  height: auto;
  margin-bottom: 10px;
}
.hero-offer {
  font-size: 92px;
  font-weight: 800;
  line-height: 1.04;
  color: #FACC15;
  -webkit-text-stroke: 12px rgba(4,6,12,0.96);
  paint-order: stroke fill;
}
.hero-sub {
  margin-top: 6px;
  font-size: 38px;
  font-weight: 800;
  color: #FFFDF8;
  -webkit-text-stroke: 6px rgba(4,6,12,0.95);
  paint-order: stroke fill;
}
.hero-pants-group {
  position: absolute;
  top: 405px;
  left: 50%;
  transform: translateX(-50%);
  width: 920px;
  height: 700px;
}
.hero-pants-left {
  position: absolute;
  left: 10px;
  top: 10px;
  width: 390px;
  height: auto;
  filter: drop-shadow(0 28px 46px rgba(0,0,0,0.9));
}
.hero-pants-right {
  position: absolute;
  right: 0;
  top: 38px;
  width: 590px;
  height: auto;
  filter: drop-shadow(0 28px 46px rgba(0,0,0,0.9));
}
.hero-checks {
  position: absolute;
  top: 1125px;
  left: 60px;
  right: 60px;
  display: flex;
  justify-content: space-between;
  gap: 14px;
}
.hero-chk {
  flex: 1;
  background: rgba(10, 15, 26, 0.94);
  border: 2px solid #FACC15;
  border-radius: 14px;
  padding: 12px 10px;
  text-align: center;
  font-size: 26px;
  font-weight: 800;
  color: #FFFDF8;
}
.hero-chk b { color: #FACC15; }
.cta-pill {
  position: absolute;
  top: 1235px;
  left: 80px;
  right: 80px;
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
"""

    html = f"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
  <title>ZENOX กางเกงคาร์โก้ขายาว ซื้อ 1 แถม 1</title>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
  <style>
{std.STANDARD_BASE_CSS}
{custom_css}
  </style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1080" data-height="1920">
  <audio id="master-audio" src="assets/audio/master_aff01.wav" data-start="0" data-duration="{dur:.3f}" preload="auto"></audio>
  <div id="stage">
    <div id="cam-rig">
      <video id="bg-master" src="assets/bg/bg_master.mp4" data-start="0" data-duration="{dur:.3f}" muted playsinline preload="auto"></video>
      <div id="bg-vignette"></div>

      <!-- SCENE 1: HOOK — ซื้อ 1 แถม 1! (0 -> {t1:.2f}s) -->
      <div id="scene-1" class="scene-layer">
        <img class="brand-mark" src="assets/product/zenox_logo_white.png" alt="โลโก้สินค้า" />
        <div id="s1-model" class="hook-card">
          <img src="assets/product/model_grey_panel.jpg" alt="ทรงกางเกงคาร์โก้จริง" />
          <div class="hook-card-cap">ทรงเกาหลี • ผ้าดีตรงปก</div>
        </div>
        <img id="s1-black" class="hook-black-cut" src="assets/product/black_pants_cutout.png" alt="กางเกงคาร์โก้สีดำ" />
        <div id="s1-promo" class="promo-burst">
          <div class="promo-burst-kicker">โปรคุ้มสุด • กางเกงคาร์โก้</div>
          <div class="promo-burst-big">ซื้อ 1 แถม 1</div>
          <div class="promo-burst-sub">ได้ไปเลย 2 ตัวเต็ม!</div>
        </div>
        <div id="s1-chips" class="hook-badge-strip">
          <div class="h-chip"><span>3 สี</span> ยอดฮิต</div>
          <div class="h-chip">ไซส์ <span>M–5XL</span></div>
          <div class="h-chip"><span>ขาจั๊ม</span> เอวยืด</div>
        </div>
      </div>

      <!-- SCENE 2: 3-COLOR LINEUP REVEAL ({t1:.2f}s -> {t2:.2f}s) -->
      <div id="scene-2" class="scene-layer">
        <div id="s2-head" class="s2-head">
          <div class="s2-kicker">เลือกสลับใส่ได้ครบ 3 สีฮิต</div>
          <div class="s2-title">ดำ • เขียวขี้ม้า • เทาเข้ม</div>
        </div>
        <img id="s2-lineup" class="s2-lineup" src="assets/product/three_colors_cutout.png" alt="ครบ 3 สีจริง" />
        <div class="swatch-row">
          <div id="sw-0" class="swatch-card"><div class="swatch-dot" style="background:#18181B;"></div><div class="swatch-name">สีดำ</div></div>
          <div id="sw-1" class="swatch-card"><div class="swatch-dot" style="background:#4E654B;"></div><div class="swatch-name">เขียวขี้ม้า</div></div>
          <div id="sw-2" class="swatch-card"><div class="swatch-dot" style="background:#56585D;"></div><div class="swatch-name">เทาเข้ม</div></div>
        </div>
      </div>

      <!-- SCENE 3: ANIMATED SVG TECHNICAL CALLOUT BREAKDOWN ({t2:.2f}s -> {t5:.2f}s) -->
      <div id="scene-3" class="scene-layer">
        <div id="s3-bar" class="s3-title-bar">
          <div class="s3-kicker">ซูมจุดเด่นจากสินค้าจริง</div>
          <div id="s3-heading" class="s3-main-title">1. เอวยางยืด + เชือกรูด</div>
        </div>
        <img id="s3-pants" class="xray-pants" src="assets/product/black_pants_cutout.png" alt="กางเกงคาร์โก้สีดำ" />
        <div id="xray-scan" class="xray-bar" style="top:320px;"></div>

        <!-- Precision SVG Leader Lines & Target Reticles -->
        <svg class="xray-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
          <!-- Point 1: Waist (x=315, y=385) -> Loupe 1 (x=608, y=475) -->
          <g id="svg-p1" opacity="0">
            <circle cx="315" cy="385" r="24" fill="rgba(250,204,21,0.22)" stroke="#FACC15" stroke-width="5"/>
            <circle cx="315" cy="385" r="8" fill="#FACC15"/>
            <path id="path-p1" d="M 339 385 L 495 385 L 608 465" fill="none" stroke="#FACC15" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="380" stroke-dashoffset="380"/>
          </g>
          <!-- Point 2: Cargo Flap Pocket (x=485, y=775) -> Loupe 2 (x=608, y=695) -->
          <g id="svg-p2" opacity="0">
            <circle cx="485" cy="775" r="26" fill="rgba(250,204,21,0.22)" stroke="#FACC15" stroke-width="5"/>
            <circle cx="485" cy="775" r="8" fill="#FACC15"/>
            <path id="path-p2" d="M 511 775 L 555 775 L 608 720" fill="none" stroke="#FACC15" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="220" stroke-dashoffset="220"/>
          </g>
          <!-- Point 3: Elastic Jogger Cuff (x=462, y=1265) -> Loupe 3 (x=608, y=970) -->
          <g id="svg-p3" opacity="0">
            <circle cx="462" cy="1265" r="24" fill="rgba(250,204,21,0.22)" stroke="#FACC15" stroke-width="5"/>
            <circle cx="462" cy="1265" r="8" fill="#FACC15"/>
            <path id="path-p3" d="M 486 1265 L 555 1265 L 608 1060" fill="none" stroke="#FACC15" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="350" stroke-dashoffset="350"/>
          </g>
        </svg>

        <!-- Real Macro Loupe Cards -->
        <div id="loupe-1" class="loupe-box" style="top:365px;">
          <div class="loupe-img-wrap"><img src="assets/product/detail_waist.jpg" alt="ซูมเอวยางยืดเชือกรูด" /></div>
          <div class="loupe-num">จุดเด่นที่ 1</div>
          <div class="loupe-head">เอวยางยืด + เชือกรูด</div>
          <div class="loupe-desc">ปรับกระชับง่าย ใส่สบายไม่อึดอัด</div>
        </div>
        <div id="loupe-2" class="loupe-box" style="top:540px;">
          <div class="loupe-img-wrap"><img src="assets/product/detail_pocket.jpg" alt="ซูมกระเป๋าข้างคาร์โก้" /></div>
          <div class="loupe-num">จุดเด่นที่ 2</div>
          <div class="loupe-head">กระเป๋าหลายช่อง</div>
          <div class="loupe-desc">ช่องซิปด้านบน + ฝาปิดใหญ่จุของจริง</div>
        </div>
        <div id="loupe-3" class="loupe-box" style="top:730px;">
          <div class="loupe-img-wrap"><img src="assets/product/detail_cuff.jpg" alt="ซูมปลายขาจั๊ม" /></div>
          <div class="loupe-num">จุดเด่นที่ 3</div>
          <div class="loupe-head">ปลายขาจั๊มเข้าข้อ</div>
          <div class="loupe-desc">ใส่คู่ผ้าใบขึ้นทรงเกาหลี ไม่กองข้อเท้า</div>
        </div>
      </div>

      <!-- SCENE 4: SIZE SPECTRUM M -> 5XL ({t5:.2f}s -> {t6:.2f}s) -->
      <div id="scene-4" class="scene-layer">
        <div id="s4-banner" class="size-stage">
          <div class="size-banner">
            <div class="size-kicker">ไซส์ใหญ่ครบทุกหุ่น ไม่ต้องกลัวคับ</div>
            <div class="size-big">M – 5XL</div>
            <div class="size-pills">
              <div id="sz-0" class="sz-pill">M</div>
              <div id="sz-1" class="sz-pill">L</div>
              <div id="sz-2" class="sz-pill">XL</div>
              <div id="sz-3" class="sz-pill">2XL</div>
              <div id="sz-4" class="sz-pill">3XL</div>
              <div id="sz-5" class="sz-pill">4XL</div>
              <div id="sz-6" class="sz-pill">5XL</div>
            </div>
            <div class="size-meter-track"><div id="sz-bar" class="size-meter-fill"></div></div>
          </div>
        </div>
        <div id="s4-split" class="fit-split">
          <div class="fit-model-frame">
            <img src="assets/product/model_grey_panel.jpg" alt="ใส่จริงทรงเกาหลี" />
            <div class="fit-cap">ใส่จริงสวยตรงปก</div>
          </div>
          <div class="fit-points">
            <div id="fp-1" class="fit-point-card">
              <div class="fp-title">ไซส์ใหญ่ถึง 5XL</div>
              <div class="fp-sub">รองรับตั้งแต่หุ่นมาตรฐานถึงไซส์ใหญ่</div>
            </div>
            <div id="fp-2" class="fit-point-card">
              <div class="fp-title">ผ้าดีตรงปก</div>
              <div class="fp-sub">ทรงสวย ใส่เที่ยวหรือใส่ทำงานก็ดูดี</div>
            </div>
            <div id="fp-3" class="fit-point-card">
              <div class="fp-title">สไตล์เกาหลีแท้</div>
              <div class="fp-sub">คล่องตัว ลุคสตรีทเท่แบบไม่ต้องแต่งเยอะ</div>
            </div>
          </div>
        </div>
      </div>

      <!-- SCENE 5: 1+1 HERO FINALE + CLEAN CTA ({t6:.2f}s -> {dur:.2f}s) -->
      <div id="scene-5" class="scene-layer">
        <div id="s5-head" class="hero-header">
          <img class="hero-logo" src="assets/product/zenox_logo_white.png" alt="โลโก้แบรนด์" />
          <div class="hero-offer">ซื้อ 1 แถม 1</div>
          <div class="hero-sub">กางเกงคาร์โก้ขายาว ขาจั๊ม เอวยืด</div>
        </div>
        <div id="s5-pants" class="hero-pants-group">
          <img class="hero-pants-right" src="assets/product/three_colors_cutout.png" alt="ครบ 3 สี" />
          <img class="hero-pants-left" src="assets/product/black_pants_cutout.png" alt="สีดำ" />
        </div>
        <div id="s5-checks" class="hero-checks">
          <div class="hero-chk"><b>✓</b> ไซส์ M–5XL</div>
          <div class="hero-chk"><b>✓</b> ครบ 3 สี</div>
          <div class="hero-chk"><b>✓</b> ผ้าดีตรงปก</div>
        </div>
        <div id="s5-cta" class="cta-pill">👇 กดดูรายละเอียดที่ตะกร้าได้เลย</div>
      </div>

      <div id="film-burn"></div>
    </div>

    <!-- LOCKED UNIFIED BOX-FREE FLOATING KINETIC SUBTITLES (bottom: 355px) -->
    {std.STANDARD_SUBTITLE_HTML}
  </div>
</div>

<script>
const DURATION = {dur:.3f};
const T1 = {t1:.3f};
const T2 = {t2:.3f};
const T3 = {t3:.3f};
const T4 = {t4:.3f};
const T5 = {t5:.3f};
const T6 = {t6:.3f};

{sub_js}

const tl = gsap.timeline({{ paused: true }});

function flashBurn(atTime) {{
  tl.fromTo("#film-burn", {{ opacity: 0 }}, {{ opacity: 0.48, duration: 0.14, ease: "power2.out", immediateRender: false }}, Math.max(0, atTime - 0.08));
  tl.to("#film-burn", {{ opacity: 0, duration: 0.24, ease: "power2.in" }}, atTime + 0.06);
}}

// === SCENE 1: HOOK (0 -> T1) ===
tl.set("#scene-1", {{ autoAlpha: 1 }}, 0);
tl.fromTo("#s1-model", {{ x: -160, opacity: 0, rotation: -8 }}, {{ x: 0, opacity: 1, rotation: -2.5, duration: 0.55, ease: "back.out(1.2)" }}, 0.05);
tl.fromTo("#s1-black", {{ x: 180, opacity: 0, scale: 0.9 }}, {{ x: 0, opacity: 1, scale: 1.0, duration: 0.55, ease: "power3.out" }}, 0.15);
tl.fromTo("#s1-promo", {{ scale: 1.9, opacity: 0, rotation: 10 }}, {{ scale: 1.0, opacity: 1, rotation: 3, duration: 0.42, ease: "back.out(1.6)" }}, 0.95);
tl.to("#s1-promo", {{ scale: 1.06, duration: 0.22, yoyo: true, repeat: 3, ease: "sine.inOut" }}, 1.45);
tl.fromTo("#s1-chips .h-chip", {{ y: 45, opacity: 0 }}, {{ y: 0, opacity: 1, stagger: 0.14, duration: 0.35, ease: "power2.out" }}, 1.35);
tl.to("#s1-black", {{ y: -14, duration: Math.max(0.5, T1 - 0.8), ease: "sine.inOut" }}, 0.7);
tl.set("#scene-1", {{ autoAlpha: 0 }}, T1);
flashBurn(T1);

// === SCENE 2: 3-COLOR LINEUP (T1 -> T2) ===
tl.set("#scene-2", {{ autoAlpha: 1 }}, T1);
tl.fromTo("#s2-head", {{ y: -50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: "power3.out", immediateRender: false }}, T1 + 0.05);
tl.fromTo("#s2-lineup", {{ scale: 0.84, y: 80, opacity: 0 }}, {{ scale: 1.0, y: 0, opacity: 1, duration: 0.55, ease: "back.out(1.1)", immediateRender: false }}, T1 + 0.10);
tl.to("#s2-lineup", {{ scale: 1.06, duration: Math.max(0.5, T2 - T1 - 0.7), ease: "none" }}, T1 + 0.65);
tl.fromTo(".swatch-card", {{ y: 45, opacity: 0 }}, {{ y: 0, opacity: 1, stagger: 0.12, duration: 0.32, ease: "power2.out", immediateRender: false }}, T1 + 0.35);
const s2Span = Math.max(1.5, T2 - T1 - 0.7);
tl.to("#sw-0", {{ borderColor: "#FACC15", scale: 1.07, duration: 0.22 }}, T1 + 0.55);
tl.to("#sw-0", {{ borderColor: "rgba(148,163,184,0.45)", scale: 1.0, duration: 0.2 }}, T1 + 0.55 + s2Span * 0.33);
tl.to("#sw-1", {{ borderColor: "#FACC15", scale: 1.07, duration: 0.22 }}, T1 + 0.55 + s2Span * 0.33);
tl.to("#sw-1", {{ borderColor: "rgba(148,163,184,0.45)", scale: 1.0, duration: 0.2 }}, T1 + 0.55 + s2Span * 0.66);
tl.to("#sw-2", {{ borderColor: "#FACC15", scale: 1.07, duration: 0.22 }}, T1 + 0.55 + s2Span * 0.66);
tl.set("#scene-2", {{ autoAlpha: 0 }}, T2);
flashBurn(T2);

// === SCENE 3: X-RAY TECHNICAL FEATURE BREAKDOWN (T2 -> T5) ===
tl.set("#scene-3", {{ autoAlpha: 1 }}, T2);
tl.fromTo("#s3-bar", {{ y: -40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.38, immediateRender: false }}, T2 + 0.04);
tl.fromTo("#s3-pants", {{ x: -120, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out", immediateRender: false }}, T2 + 0.06);
tl.fromTo("#xray-scan", {{ autoAlpha: 0.9, y: 0 }}, {{ autoAlpha: 0, y: 1000, duration: 1.15, ease: "power1.inOut", immediateRender: false }}, T2 + 0.15);

// Feature 1: Waist + Drawstring (T2 -> T3)
tl.to("#svg-p1", {{ opacity: 1, duration: 0.2 }}, T2 + 0.25);
tl.to("#path-p1", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.55, ease: "power2.out" }}, T2 + 0.28);
tl.fromTo("#loupe-1", {{ autoAlpha: 0, x: 90, scale: 0.9 }}, {{ autoAlpha: 1, x: 0, scale: 1.0, duration: 0.45, ease: "back.out(1.2)", immediateRender: false }}, T2 + 0.35);
tl.to("#loupe-1", {{ autoAlpha: 0, y: -30, duration: 0.25 }}, T3 - 0.18);
tl.to("#svg-p1", {{ opacity: 0.22, duration: 0.25 }}, T3 - 0.18);

// Feature 2: Cargo Flap + Zip Pockets (T3 -> T4)
tl.to("#svg-p2", {{ opacity: 1, duration: 0.2 }}, T3 + 0.08);
tl.to("#path-p2", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.5, ease: "power2.out" }}, T3 + 0.10);
tl.fromTo("#loupe-2", {{ autoAlpha: 0, x: 90, scale: 0.9 }}, {{ autoAlpha: 1, x: 0, scale: 1.0, duration: 0.45, ease: "back.out(1.2)", immediateRender: false }}, T3 + 0.16);
tl.to("#s3-pants", {{ scale: 1.04, duration: 0.4, ease: "power2.out" }}, T3 + 0.1);
tl.to("#loupe-2", {{ autoAlpha: 0, y: -30, duration: 0.25 }}, T4 - 0.18);
tl.to("#svg-p2", {{ opacity: 0.22, duration: 0.25 }}, T4 - 0.18);

// Feature 3: Elastic Jogger Cuff (T4 -> T5)
tl.to("#svg-p3", {{ opacity: 1, duration: 0.2 }}, T4 + 0.08);
tl.to("#path-p3", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.5, ease: "power2.out" }}, T4 + 0.10);
tl.fromTo("#loupe-3", {{ autoAlpha: 0, x: 90, scale: 0.9 }}, {{ autoAlpha: 1, x: 0, scale: 1.0, duration: 0.45, ease: "back.out(1.2)", immediateRender: false }}, T4 + 0.16);
tl.to("#s3-pants", {{ scale: 1.0, y: -25, duration: 0.45, ease: "power2.out" }}, T4 + 0.1);
tl.set("#scene-3", {{ autoAlpha: 0 }}, T5);
flashBurn(T5);

// === SCENE 4: SIZE SPECTRUM M -> 5XL + FIT CHECK (T5 -> T6) ===
tl.set("#scene-4", {{ autoAlpha: 1 }}, T5);
tl.fromTo("#s4-banner", {{ y: -60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "power3.out", immediateRender: false }}, T5 + 0.05);
tl.to("#sz-bar", {{ width: "100%", duration: 1.35, ease: "power2.out" }}, T5 + 0.25);
for (let k = 0; k < 7; k++) {{
  tl.to("#sz-" + k, {{ backgroundColor: "#FACC15", borderColor: "#FFFDF8", color: "#0F172A", scale: 1.08, duration: 0.18 }}, T5 + 0.25 + k * 0.18);
}}
tl.fromTo("#s4-split .fit-model-frame", {{ x: -90, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.48, ease: "power3.out", immediateRender: false }}, T5 + 0.35);
tl.fromTo("#s4-split .fit-point-card", {{ x: 90, opacity: 0 }}, {{ x: 0, opacity: 1, stagger: 0.18, duration: 0.38, ease: "power2.out", immediateRender: false }}, T5 + 0.45);
tl.set("#scene-4", {{ autoAlpha: 0 }}, T6);
flashBurn(T6);

// === SCENE 5: 1+1 HERO FINALE + CLEAN CTA (T6 -> DURATION) ===
tl.set("#scene-5", {{ autoAlpha: 1 }}, T6);
tl.fromTo("#s5-head", {{ scale: 1.35, opacity: 0 }}, {{ scale: 1.0, opacity: 1, duration: 0.45, ease: "back.out(1.4)", immediateRender: false }}, T6 + 0.04);
tl.fromTo(".hero-pants-right", {{ x: 120, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out", immediateRender: false }}, T6 + 0.12);
tl.fromTo(".hero-pants-left", {{ x: -120, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out", immediateRender: false }}, T6 + 0.18);
tl.fromTo("#s5-checks .hero-chk", {{ y: 36, opacity: 0 }}, {{ y: 0, opacity: 1, stagger: 0.12, duration: 0.32, immediateRender: false }}, T6 + 0.55);
tl.fromTo("#s5-cta", {{ scale: 0.8, opacity: 0 }}, {{ scale: 1.0, opacity: 1, duration: 0.4, ease: "back.out(1.6)", immediateRender: false }}, T6 + 0.85);
tl.to("#s5-cta", {{ scale: 1.05, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }}, T6 + 1.3);

// Deterministic Subtitle + Dynamic Feature Heading + DOM Scene Culling (3x faster Chromium capture!)
const s3HeadingEl = document.getElementById("s3-heading");
const scEls = [
  document.getElementById("scene-1"),
  document.getElementById("scene-2"),
  document.getElementById("scene-3"),
  document.getElementById("scene-4"),
  document.getElementById("scene-5"),
];
const syncState = {{ p: 0 }};

function renderOverlay(t) {{
  const activeIdx = (t < T1) ? 0 : (t < T2) ? 1 : (t < T5) ? 2 : (t < T6) ? 3 : 4;
  for (let i = 0; i < scEls.length; i++) {{
    if (scEls[i]) scEls[i].style.display = (i === activeIdx) ? "block" : "none";
  }}
  if (s3HeadingEl) {{
    if (t < T3) s3HeadingEl.textContent = "1. เอวยางยืด + เชือกรูด";
    else if (t < T4) s3HeadingEl.textContent = "2. กระเป๋าหลายช่อง + ฝาปิดใหญ่";
    else s3HeadingEl.textContent = "3. ปลายขาจั๊มทรงเกาหลี";
  }}
  renderStandardSubtitles(t);
}}

tl.to(syncState, {{ p: 1, duration: DURATION, ease: "none", onUpdate: () => renderOverlay(tl.time()) }}, 0);
renderOverlay(0);

window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"[HTML BUILT] {OUT_HTML} (duration={dur:.2f}s, subtitles={len(cues)}, T1={t1:.2f} T2={t2:.2f} T3={t3:.2f} T4={t4:.2f} T5={t5:.2f} T6={t6:.2f})")


if __name__ == "__main__":
    build_html()
