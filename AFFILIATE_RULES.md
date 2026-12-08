# 🛍 HyperFrames Affiliate Studio v1.0 — กฎเหล็กการผลิตคลิปขาย 30 วินาที (แยกขาดจากระบบสารคดีหลัก)

ระบบนี้แยกขาดจาก `hyperframes-studio` (สารคดี 90 วิ) 100% เพื่อสร้าง **คลิป Affiliate 9:16 ความยาว 28–30 วินาที (30fps MP4 จริงพร้อมลงขายทันที)** โดยใช้ **ตัวละครประจำช่อง (`CHAR-HOST-01`) + รูปสินค้าจริงของผู้ใช้** มาเจนฉากไลฟ์สไตล์สมจริง ผสานกับ **Motion Infographic + แผนภาพผ่าตัด SVG + เสียงพากย์ไทย 3.8 Flash TTS**

---

## 🔒 1. ระบบตัวละครประจำช่อง + Product Reference Lock (หัวใจของระบบ)

1. **ตัวละครหลัก 1 คนคงที่ทุกคลิป:** ค่าเริ่มต้นคือ **`CHAR-HOST-01` ("นนท์ / Non")** เก็บ Reference Sheet ไว้ที่ `characters/host_01_non/char_sheet_16x9.jpg` และล็อกไว้ใน `characters/character_registry.json`
2. **ทุกครั้งที่รับรูปสินค้าใหม่จากผู้ใช้:**
   - **บังคับแนบทั้ง 2 ภาพคู่กัน** ใน `generate_image(ImagePaths=[char_sheet, real_product_photo])` เพื่อเจนฉาก 9:16 ของตัวละคร `CHAR-HOST-01` กำลัง **ใส่จริง / ถือจริง / ใช้งานจริง** กับสินค้าต้นฉบับ (ห้ามแต่งสี/ทรง/โลโก้/ฉลากสินค้าเพี้ยนจากรูปจริงเด็ดขาด!)
   - **ชุดภาพมาตรฐานต่อแคมเปญ 30 วิ (4–6 ฉาก 9:16):**
     - `scene_01_hook.jpg` — ตัวละครทำท่าตื่นตา/โชว์สินค้า + จังหวะหยุดนิ้ว 0–3 วิ
     - `scene_02_lifestyle.jpg` — ตัวละครใช้งาน/สวมใส่สินค้าจริงในบริบทชีวิตประจำวัน (เต็มตัวหรือครึ่งตัว)
     - `scene_03_closeup.jpg` — โคลสอัปจุดเด่นสินค้าจริงในมือ/บนตัวละคร + ไดคัตสินค้าจริง + แว่นขยาย X-Ray SVG
     - `scene_04_hero_cta.jpg` — ตัวละครยิ้มมั่นใจ/ยกนิ้วโป้งคู่สินค้าจริงพร้อมปิดการขาย
   - ทุกภาพที่เจนต้องผ่าน **Visual QA (`view_file`)** ตรวจทั้งความเหมือนหน้าตัวละคร และความตรงปกของสินค้าก่อนเอาเข้าเรนเดอร์!
3. **3D Parallax & Motion Background:** นำภาพฉากตัวละครคู่สินค้า + ภาพสตูดิโอ มาทำ Ken Burns / 3D Depth Parallax รวมเป็น **`assets/bg/bg_master.mp4`** แทร็กเดียว (`1080×1920`, `30fps`, `-g 15`, ตัดภาพไวทุก 2.5–3.8 วิ)

---

## 🎯 2. โครงสร้างปิดการขาย 30 วินาที (3-Act Commercial Architecture)

| ช่วงเวลา | หน้าที่ | สิ่งที่ต้องปรากฏบนจอ |
| :--- | :--- | :--- |
| **0–3.5 วิ** | **Thumb-Stop Hook** | `CHAR-HOST-01` คู่สินค้าจริง + ป้าย Hook/โปรโมชัน (ถ้าผู้ใช้ให้) + เสียงเปิดประโยคดึงดูดทันที |
| **3.5–22 วิ** | **Proof & X-Ray Feature Breakdown** | สลับฉากตัวละครใช้จริง + ไดคัตสินค้าจริง + **เส้นชี้จุดเด่น SVG + แว่นขยายซูมรายละเอียดจริง** + ตารางสี/ไซส์/สเปกจริง |
| **22–30 วิ** | **Hero Recap + Clean CTA** | `CHAR-HOST-01` คู่สินค้าครบเซ็ต + เช็กลิสต์ 3 จุดเด่น + ปุ่ม CTA ชวนกดตะกร้า (`กดดูรายละเอียดที่ตะกร้าได้เลย`) |

---

## 🛡️ 3. กฎเหล็ก Claim Safety & มาตรฐานงานภาพ/เสียง (Auto-Blocked ใน `engine/affiliate_qa.py`)

1. **ตรงปก 100% — ห้ามแต่งข้อมูลเกินจริงเด็ดขาด:**
   - ห้ามแต่งราคา ส่วนลด คะแนนรีวิว ยอดขาย หรือสเปก/เปอร์เซ็นต์ที่ผู้ใช้ไม่ได้ให้
   - ห้ามกล่าวอ้างทางการแพทย์/สุขภาพเกินจริง
   - **อนุญาต** ชื่อแบรนด์จริง (เช่น `ZENOX`), ไซส์มาตรฐาน (`M–5XL`), รุ่น/หน่วยสเปกจริง และการใช้ภาพสินค้า/ตัวละครซ้ำเพื่อความต่อเนื่อง (ต่างจากระบบสารคดีหลัก!)
2. **ซับไตเติลไร้กล่องขอบดำวิ่งทีละคำ (`engine/affiliate_standard.py`):**
   - บังคับ `import engine.affiliate_standard` ทุกแคมเปญ
   - ล็อกตำแหน่ง **`bottom: 355px`** คงที่ทุกเฟรม ห้ามมีกล่อง/พื้นหลัง/เส้นขอบ (`background: transparent; border: none`)
   - ฟอนต์ **`Prompt-ExtraBold` `56px`** + **`-webkit-text-stroke: 11px rgba(4,6,12,0.96)`** + ไฮไลต์วิ่งทีละคำ `.sub-tok` / `.sub-tok.on` / สีทอง `.sub-tok.acc`
3. **ไร้ Top HUD ลอย:** ห้ามแถบสถานะ/แคปชันลอยบังขอบบน และองค์ประกอบกราฟิก/ปุ่ม CTA ทั้งหมดต้องอยู่เหนือซับ (`y <= 1385px`)
4. **ไร้ `backdrop-filter` และ CSS `transition`:** อนิเมชันทั้งหมดต้องขับเคลื่อนด้วย GSAP (`window.__timelines["main"]`) แบบ deterministic 30fps พร้อม DOM Culling (`display: none` ฉากที่ไม่ active)
5. **เสียงพากย์ & Mastering:**
   - `gemini-3.8-flash-tts` (`v1beta`, `Puck`, `temperature=1`, `tempo=1.0`, ห้ามเร่งความเร็วเพื่อยัดบท!)
   - ความยาวเสียงพูดธรรมชาติ **25–28.2 วิ** รวมท้ายคลิป **28–30.0 วิ**
   - มิกซ์ BGM โทนสดใส/สตรีท (`bgm_bartalk.wav` / `bgm_reveal.wav`) + SFX ตามจังหวะเปิดจุดเด่น ที่ **`-14 LUFS`**
   - ผ่าน **Verbatim Audio QC >= 9/10** (`prompt_leak_detected: false`) ทั้ง Raw WAV, Master WAV และ Final MP4
6. **Zero-Timeout 3-Chunk Render + Cover 9:16:**
   - เรนเดอร์ด้วย `engine/render_chunks.py` แบ่ง 3 ช่วง (~9.6–10 วิ/ช่วง, `-w 1 -q draft --video-frame-format=jpg --low-memory-mode --experimental-fast-capture=false`)
   - ฝังปก 9:16 (`Prompt-ExtraBold`, ผ่านกรอบ 3:4 Safe Zone `y=240..1680`) เป็น `attached_pic=1` (ห้ามใส่ `-shortest` คู่กับ `attached_pic`!)
   - ตรวจ `decode_errors: 0` และแคปเฟรมจาก MP4 จริงตรวจตาเปล่าก่อนส่งมอบเสมอ
7. **ส่งมอบครบชุด:**
   - ส่งไฟล์ MP4 (`--video`) + ปก (`--photo`) เข้า Telegram โดยตรง
   - อัปโหลดขึ้น Google Drive โฟลเดอร์ Affiliate (`1DaX-ltIh5DHTt-qGrK3rRZxmdz-M5nXW`)
   - ส่ง **3 กล่อง Copy** (Title / Caption / 5 Hashtags) พร้อมโพสต์ TikTok Shop / Shopee Video / Reels ทันที!
