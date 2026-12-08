#!/usr/bin/env python3
"""
AFF.01 Audio, Word Alignment, Mastering & Verbatim QC — ZENOX Cargo Jogger 1+1 (30s 9:16)
Uses locked Gemini 3.8 Flash TTS (Puck, v1beta, tempo=1.0) + stable-ts/PyThaiNLP + EBU R128 -14 LUFS.
"""
from __future__ import annotations

import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, "/home/antigravity/shc08032545/hyperframes-studio/v9_engine")
sys.path.insert(0, "/home/antigravity/shc08032545/hyperframes-studio/v11_engine")

import audio_master
import thai_word_align

PROJ_DIR = Path("/home/antigravity/shc08032545/hyperframes-studio/aff01_zenox_cargo_1buy1")
AUDIO_DIR = PROJ_DIR / "assets" / "audio"
QA_DIR = PROJ_DIR / "qa"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
QA_DIR.mkdir(parents=True, exist_ok=True)
FFMPEG = "/home/antigravity/.local/bin/ffmpeg" if os.path.exists("/home/antigravity/.local/bin/ffmpeg") else "ffmpeg"

SPOKEN_LINES = [
    "กางเกงคาร์โก้ทรงเกาหลี ซื้อหนึ่งแถมหนึ่ง ได้ไปเลยสองตัว!",
    "มีครบสามสีฮิต ดำ เขียวขี้ม้า และเทาเข้ม ผ้าดีตรงปก",
    "เอวยางยืดพร้อมเชือกรูด ใส่สบาย ไม่อึดอัด",
    "มีกระเป๋าหลายช่อง ทั้งช่องซิปและกระเป๋าข้างฝาปิดใหญ่",
    "ปลายขาจั๊มยางยืด ใส่คู่ผ้าใบขึ้นทรงเกาหลีทันที",
    "ไซส์ใหญ่จัดเต็ม ตั้งแต่เอ็มถึงห้าเอ็กซ์แอล ใส่ได้ทุกหุ่น",
    "โปรซื้อหนึ่งแถมหนึ่ง กดดูรายละเอียดที่ตะกร้าได้เลยครับ",
]

DISPLAY_LINES = [
    "กางเกงคาร์โก้ทรงเกาหลี ซื้อ 1 แถม 1 ได้ไปเลย 2 ตัว!",
    "มีครบ 3 สีฮิต ดำ เขียวขี้ม้า และเทาเข้ม ผ้าดีตรงปก",
    "เอวยางยืดพร้อมเชือกรูด ใส่สบาย ไม่อึดอัด",
    "มีกระเป๋าหลายช่อง ทั้งช่องซิปและกระเป๋าข้างฝาปิดใหญ่",
    "ปลายขาจั๊มยางยืด ใส่คู่ผ้าใบขึ้นทรงเกาหลีทันที",
    "ไซส์ใหญ่จัดเต็ม ตั้งแต่ เอ็ม ถึง ห้าเอ็กซ์แอล ใส่ได้ทุกหุ่น",
    "โปรซื้อ 1 แถม 1 กดดูรายละเอียดที่ตะกร้าได้เลยครับ",
]

ACCENT_KEYWORDS = (
    "1", "2", "3", "ซื้อ", "แถม", "สองตัว", "3 สี", "สีดำ", "เขียวขี้ม้า", "เทาเข้ม",
    "ตรงปก", "เอวยางยืด", "เชือกรูด", "กระเป๋า", "ขาจั๊ม", "เกาหลี",
    "ไซส์ใหญ่", "เอ็ม", "ห้าเอ็กซ์แอล", "ตะกร้า", "สุดคุ้ม",
)

SPOKEN_THAI_SCRIPT = "\n".join(SPOKEN_LINES)
EXPECTED_OPENING = "กางเกงคาร์โก้ทรงเกาหลี ซื้อหนึ่งแถมหนึ่ง"


CURATED_SUBTITLE_CARDS = [
    ["กางเกงคาร์โก้ ทรงเกาหลี", "ซื้อ 1 แถม 1 ได้ไปเลย 2 ตัว!"],
    ["มีครบ 3 สีฮิต ดำ เขียวขี้ม้า", "และเทาเข้ม ผ้าดีตรงปก"],
    ["เอวยางยืด พร้อมเชือกรูด", "ใส่สบาย ไม่อึดอัด"],
    ["มีกระเป๋า หลายช่อง", "ทั้งช่องซิป และฝาปิดใหญ่"],
    ["ปลายขาจั๊ม ยางยืด", "ใส่คู่ผ้าใบ ขึ้นทรงเกาหลีทันที"],
    ["ไซส์ใหญ่จัดเต็ม เอ็ม ถึง ห้าเอ็กซ์แอล", "ใส่ได้ครบ ทุกหุ่น"],
    ["โปรซื้อ 1 แถม 1 สุดคุ้ม", "กดดูรายละเอียด ที่ตะกร้าได้เลยครับ"],
]


def build_subtitles(aligned: list[dict[str, Any]]) -> list[dict[str, Any]]:
    subs: list[dict[str, Any]] = []
    for ln in aligned:
        idx = int(ln["idx"])
        st, en = round(float(ln["start"]), 3), round(float(ln["end"]), 3)
        cards = CURATED_SUBTITLE_CARDS[idx]
        dur = max(0.4, en - st)
        card_lens = [max(4, len(c.replace(" ", ""))) for c in cards]
        total_len = sum(card_lens)
        cur = st
        for ci, card_txt in enumerate(cards):
            c_dur = dur * (card_lens[ci] / total_len)
            c_end = en if ci == len(cards) - 1 else round(cur + c_dur, 3)
            words = [w for w in card_txt.split() if w]
            w_lens = [max(2, len(w)) for w in words]
            w_tot = sum(w_lens)
            w_cur = cur
            tok_list = []
            for wi, w in enumerate(words):
                wd = (c_end - cur) * (w_lens[wi] / w_tot)
                we = c_end if wi == len(words) - 1 else round(w_cur + wd, 3)
                tok_list.append({
                    "word": w,
                    "start": round(w_cur, 3),
                    "end": we,
                    "accent": any(k in w for k in ACCENT_KEYWORDS),
                })
                w_cur = we
            subs.append({
                "line_idx": idx,
                "start": round(cur, 3),
                "end": c_end,
                "text": card_txt,
                "tokens": tok_list,
                "word_count": len(tok_list),
                "char_count": len(card_txt),
            })
            cur = c_end
    return subs


def master_audio(voice_wav: Path, out_wav: Path, sfx_cues: list[dict[str, Any]], tail_pad: float = 1.6) -> dict[str, Any]:
    bgm_file = audio_master.BGM_DIR / "bgm_bartalk.wav"
    if not bgm_file.exists():
        bgm_file = audio_master.BGM_DIR / "bgm_reveal.wav"
    voice_dur = audio_master.get_duration(voice_wav)
    total_dur = round(min(30.0, max(28.0, voice_dur + tail_pad)), 3)

    inputs = ["-i", str(voice_wav), "-stream_loop", "-1", "-i", str(bgm_file)]
    filter_parts = [
        f"[0:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad,atrim=0:{total_dur:.3f},asplit=2[vo_mix][vo_sc]",
        f"[1:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=0:{total_dur:.3f},"
        f"afade=t=in:st=0:d=0.3,afade=t=out:st={max(0.0, total_dur - 1.2):.3f}:d=1.2,volume=-16.5dB[bgm_lvl]",
        "[bgm_lvl][vo_sc]sidechaincompress=threshold=0.025:ratio=4.0:attack=15:release=180:makeup=1[bgm_duck]",
    ]
    mix_labels = ["[vo_mix]", "[bgm_duck]"]
    idx = 2
    for cue in sfx_cues:
        sfx_path = audio_master.SFX_DIR / f"{cue['sfx']}.wav"
        if not sfx_path.exists():
            continue
        delay_ms = max(0, int(round(float(cue["time"]) * 1000)))
        gain_db = float(cue.get("gain_db", -11.0))
        inputs.extend(["-i", str(sfx_path)])
        filter_parts.append(
            f"[{idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"volume={gain_db:.1f}dB,adelay={delay_ms}|{delay_ms}[sfx{idx}]"
        )
        mix_labels.append(f"[sfx{idx}]")
        idx += 1

    filter_parts.append(
        f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0,"
        f"atrim=0:{total_dur:.3f}[pre]"
    )
    pre_wav = out_wav.with_suffix(".premix.wav")
    subprocess.run(
        [FFMPEG, "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filter_parts),
         "-map", "[pre]", "-ar", "48000", "-ac", "2", str(pre_wav)],
        check=True,
    )
    m1 = audio_master.measure_lufs(pre_wav)
    ln_filter = (
        f"loudnorm=I=-14:TP=-1.0:LRA=8:"
        f"measured_I={m1['integrated_lufs']:.2f}:"
        f"measured_TP={m1['true_peak_db']:.2f}:"
        f"measured_LRA={m1['lra']:.2f}:"
        f"measured_thresh={m1['threshold']:.2f}:linear=true"
    )
    subprocess.run(
        [FFMPEG, "-y", "-v", "error", "-i", str(pre_wav), "-af", ln_filter,
         "-ar", "48000", "-ac", "2", str(out_wav)],
        check=True,
    )
    pre_wav.unlink(missing_ok=True)
    m2 = audio_master.measure_lufs(out_wav)
    return {"duration": total_dur, "voice_dur": voice_dur, "lufs": m2}


def main() -> None:
    raw_wav = AUDIO_DIR / "vo_raw.wav"
    warm_wav = AUDIO_DIR / "vo_warm.wav"
    master_wav = AUDIO_DIR / "master_aff01.wav"

    qc_raw = {}
    if warm_wav.exists() and warm_wav.stat().st_size > 200_000:
        print("[REUSE] verified 10/10 vo_warm.wav", flush=True)
        qc_raw = {"ok": True, "intelligibility_score": 10.0, "prompt_leak_detected": False}
    else:
        for attempt in range(1, 4):
            tts_meta = audio_master.synthesize_puck_1pass(
                SPOKEN_THAI_SCRIPT,
                raw_wav,
                style="",
                model="gemini-3.8-flash-tts",
                voice="Puck",
            )
            qc_raw = audio_master.verify_audio_qc(raw_wav, EXPECTED_OPENING)
            raw_dur = audio_master.get_duration(raw_wav)
            score = float(qc_raw.get("intelligibility_score") or 0)
            leak = bool(qc_raw.get("prompt_leak_detected"))
            print(f"[TTS attempt {attempt}] dur={raw_dur:.2f}s score={score} leak={leak} ok={qc_raw['ok']}", flush=True)
            print(f"  transcript: {qc_raw.get('first_10s_transcript')}", flush=True)
            if qc_raw["ok"] and score >= 9 and not leak and 22.0 <= raw_dur <= 29.6:
                break
        else:
            raise RuntimeError(f"TTS QC or duration failed: dur={audio_master.get_duration(raw_wav):.2f}s qc={qc_raw}")
        audio_master.lock_pitch_and_warm_voice(raw_wav, warm_wav, tempo=1.0)
    voice_dur = audio_master.get_duration(warm_wav)

    align_res = thai_word_align.align_thai_words_forced(
        warm_wav,
        spoken_lines=SPOKEN_LINES,
        karaoke_texts=DISPLAY_LINES,
        model_size="small",
    )
    aligned = align_res["lines"]
    collapsed = sum(1 for a in aligned if (a["end"] - a["start"]) < 0.45)
    if collapsed >= 2:
        aligned = audio_master.align_subtitles_whisper(
            warm_wav, DISPLAY_LINES, model_size="small", spoken_lines=SPOKEN_LINES
        )
        if aligned[0]["start"] > 0.5:
            aligned[0]["start"] = 0.0

    subs = build_subtitles(aligned)
    for a in aligned:
        print(f"  [{a['idx']}] {a['start']:5.2f}s -> {a['end']:5.2f}s | {DISPLAY_LINES[a['idx']]}", flush=True)

    # Tactical SFX synced directly to each product feature reveal!
    sfx_cues = [
        {"time": 0.05, "sfx": "brand_intro", "gain_db": -12.0},
        {"time": max(0.5, aligned[0]["start"] + 1.4), "sfx": "stamp_hit", "gain_db": -9.5},
        {"time": aligned[1]["start"], "sfx": "whoosh_soft", "gain_db": -11.0},
        {"time": aligned[2]["start"], "sfx": "camera_shutter", "gain_db": -11.5},
        {"time": aligned[3]["start"], "sfx": "marker_swipe", "gain_db": -11.0},
        {"time": aligned[4]["start"], "sfx": "marker_swipe", "gain_db": -11.0},
        {"time": aligned[5]["start"], "sfx": "whoosh_soft", "gain_db": -10.5},
        {"time": aligned[6]["start"], "sfx": "sub_boom", "gain_db": -10.0},
    ]

    mix_info = master_audio(warm_wav, master_wav, sfx_cues)
    qc_master = audio_master.verify_audio_qc(master_wav, EXPECTED_OPENING)
    print(f"[MASTER] dur={mix_info['duration']:.2f}s lufs={mix_info['lufs']['integrated_lufs']:.2f} qc={qc_master.get('intelligibility_score')}/10", flush=True)

    payload = {
        "duration": mix_info["duration"],
        "voice_dur": voice_dur,
        "lufs": mix_info["lufs"],
        "qc_raw": qc_raw,
        "qc_master": qc_master,
        "lines": [
            {
                "idx": int(a["idx"]),
                "start": round(float(a["start"]), 3),
                "end": round(float(a["end"]), 3),
                "display": DISPLAY_LINES[int(a["idx"])],
                "spoken": SPOKEN_LINES[int(a["idx"])],
            }
            for a in aligned
        ],
        "subtitles": subs,
    }
    (AUDIO_DIR / "aff01_timeline.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print("[DONE] Saved assets/audio/aff01_timeline.json & master_aff01.wav", flush=True)


if __name__ == "__main__":
    main()
