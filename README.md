# 🛍 HyperFrames Affiliate Studio v1.0

Dedicated **30-Second (`9:16`, `30fps`) Character-Driven Affiliate Commercial & Motion Infographic Engine** — completely separated from `hyperframes-studio` (long-form documentary engine).

## ✨ Core Concept: 1 Virtual Presenter + Real Product Reference → Rendered 30s MP4

1. **Locked Channel Presenter (`CHAR-HOST-01` — "นนท์ / Non"):**
   - Stored in [`characters/host_01_non/char_sheet_16x9.jpg`](characters/host_01_non/char_sheet_16x9.jpg) & [`characters/character_registry.json`](characters/character_registry.json).
   - Every new product photo sent by the user is paired directly with `CHAR-HOST-01` via multi-image reference generation (`[char_sheet, real_product_photo]`) so the **exact same Thai presenter** wears, holds, and demonstrates the **exact real product** across every campaign!
2. **HyperFrames 30fps Motion Infographic Engine (`engine/`):**
   - [`engine/affiliate_standard.py`](engine/affiliate_standard.py) — Single Source of Truth (box-free borderless `Prompt-ExtraBold` `56px` stroke subtitles locked at `bottom: 355px`, word-by-word kinetic `.sub-tok` gold highlights, zero Top HUD, Promo Bursts, X-Ray Macro Loupes, CTA Pills).
   - [`engine/affiliate_qa.py`](engine/affiliate_qa.py) — Dedicated Affiliate Pre-Render & Post-Render QA (enforces Claim Safety + box-free subtitles + `0` decode errors + embedded 9:16 cover, while allowing real brand names, `M–5XL` sizes, and product/character continuity).
   - [`engine/render_chunks.py`](engine/render_chunks.py) — Zero-timeout 3-chunk 30fps renderer + commercial polish + 9:16 cover embed (`attached_pic=1`).
3. **Production Rules:** See [`AFFILIATE_RULES.md`](AFFILIATE_RULES.md).

## 📂 Directory Layout

```text
hyperframes-affiliate/
├── AFFILIATE_RULES.md
├── characters/
│   ├── character_registry.json
│   └── host_01_non/
│       ├── char_sheet_16x9.jpg
│       └── demo_zenox_cargo_9x16.jpg
├── engine/
│   ├── affiliate_standard.py
│   ├── affiliate_qa.py
│   └── render_chunks.py
├── assets/
│   ├── fonts/ (Prompt SemiBold/Bold/ExtraBold)
│   ├── bgm/   (bgm_bartalk.wav, bgm_reveal.wav)
│   └── sfx/
└── campaigns/
    └── aff01_zenox_cargo_1buy1/
```
