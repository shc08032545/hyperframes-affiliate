#!/usr/bin/env python3
"""
HyperFrames Affiliate Studio v1.0 — Multi-Image Reference Scene Generator
Pairs CHAR-HOST-01 (character reference sheet) + real product photo(s) via Google AI Studio
Gemini Image models (gemini-3.1-flash-image -> gemini-2.5-flash-image -> gemini-3.1-flash-lite-image)
with exact 9:16 vertical framing.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, "/home/antigravity/shc08032545/hyperframes-studio/v9_engine")
import audio_master
from google import genai
from google.genai import types

FALLBACK_MODELS = [
    "gemini-3.1-flash-image",
    "gemini-2.5-flash-image",
    "gemini-3-pro-image",
    "gemini-3.1-flash-lite-image",
]


def generate_scene(
    prompt: str,
    ref_images: list[str | Path],
    out_path: str | Path,
    aspect_ratio: str = "9:16",
    models: list[str] | None = None,
) -> Path:
    client = genai.Client(api_key=audio_master.load_google_api_key())
    contents: list = []
    for p in ref_images:
        contents.append(Image.open(p).convert("RGB"))
    contents.append(prompt)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    last_err = None
    for mdl in (models or FALLBACK_MODELS):
        try:
            resp = client.models.generate_content(
                model=mdl,
                contents=contents,
                config=types.GenerateContentConfig(
                    response_modalities=["IMAGE"],
                    image_config=types.ImageConfig(aspect_ratio=aspect_ratio),
                ),
            )
            for cand in (resp.candidates or []):
                for part in (cand.content.parts or []):
                    if getattr(part, "inline_data", None) and part.inline_data.data:
                        img = Image.open(io.BytesIO(part.inline_data.data)).convert("RGB")
                        img.save(out, format="JPEG", quality=94)
                        print(f"[IMG OK] {out.name} via {mdl} ({img.size[0]}x{img.size[1]})", flush=True)
                        return out
        except Exception as e:
            last_err = e
            print(f"[IMG WARN] {mdl} failed: {str(e)[:140]}", flush=True)
    raise RuntimeError(f"All Gemini image models failed for {out.name}: {last_err}")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--aspect", default="9:16")
    ap.add_argument("--ref", action="append", required=True)
    ap.add_argument("--prompt", required=True)
    args = ap.parse_args()
    generate_scene(args.prompt, args.ref, args.out, aspect_ratio=args.aspect)
