# Lab 05 — ทำคลิปวิดีโอ (45 นาที)

**เป้าหมาย:** ทำคลิปแนวตั้ง 45 วินาที อธิบายฟีเจอร์ "บอทอ่านแชทเป็นออร์เดอร์" ของ demo-shop แล้ว render เป็น MP4 **1080p ขึ้นไป**

## แนวคิด: คลิปคือโค้ดที่ render เป็นวิดีโอ

AI เขียนบทและฉากเป็น HTML แล้ว HyperFrames render เป็น MP4 Dev จึงทำคลิปสาธิตระบบ คลิปสอนใช้งาน และคลิปเปิดตัวได้เอง

| ขั้น | ใครทำ | Skill / เครื่องมือ |
|---|---|---|
| บท, hook, ซับ, prompt ภาพ | DeepSeek | — |
| เสียงพากย์ | edge-tts (ฟรี) หรือ ElevenLabs | `genhaha-*` |
| ภาพ | หน้าจอระบบจริง, Codex สร้างภาพ | `media-use` |
| ฉากและ render | Claude Code / DeepSeek | `hyperframes`, `hyperframes-registry` (~450 block) |
| ตรวจเฟรม | AI ดูเฟรม + คนดูรอบสุดท้าย | — |

DeepSeek ทำได้แค่ส่วน "สมอง" สร้างภาพหรือเสียงเองไม่ได้

## เลือกแบบคลิป

| Skill | แบบคลิป |
|---|---|
| `product-video` | เปิดตัว Product / ฟีเจอร์ใหม่ |
| `genhaha-lesson` | คลิปสอนสั้นแบบการ์ดติว |
| `genhaha-presenter-explainer` | มีพิธีกรเล่าคู่ไดอะแกรมและหน้าจอ (ใช้ใน Lab นี้) |
| `genhaha-free-style` | ตามสีแบรนด์บริษัท |
| `genhaha-three-3d` | ฉาก 3D |
| `hyperframes:figma` | ดึง design จาก Figma มาทำคลิป |

## ขั้นที่ 1 — เตรียมภาพหน้าจอจริง

รัน eval แล้วแคปหน้าจอ terminal ที่เห็นผล หรือแคปไฟล์ `data/chats.jsonl` คู่กับผล JSON เก็บไว้ที่ `media/` 2–3 ภาพ

## ขั้นที่ 2 — เขียนบท (DeepSeek)

```
เขียนบทคลิปแนวตั้ง 45 วินาที ภาษาไทย อธิบายฟีเจอร์ orderbot ของ demo-shop
ข้อมูลจาก orderbot/extract.py และ data/chats.jsonl เท่านั้น
โครง: hook 3 วินาที → ปัญหาแม่ค้าอ่านแชทไม่ทัน → บอทแปลงแชทเป็นออร์เดอร์ → ตัวอย่างจริง 1 เคส → ปิด
แบ่งเป็นฉาก ฉากละ 1–2 ประโยค ระบุภาพที่ใช้ในแต่ละฉาก บันทึกเป็น video/script.md
```

## ขั้นที่ 3 — ประกอบคลิป

ใน Claude Code:

```
ใช้ skill genhaha-presenter-explainer ทำคลิปจาก video/script.md
เสียงพากย์ edge-tts ภาษาไทย ใส่ภาพหน้าจอจาก media/ ซับคาราโอเกะ
render ขนาด 1080x1920 เป็น video/orderbot.mp4
```

## ขั้นที่ 4 — ตรวจ

- ดูคลิปทั้งเรื่อง 1 รอบ: ซับตรงเสียงไหม ตัวหนังสือล้นจอไหม
- เช็กความละเอียด:

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 video/orderbot.mp4
```

ต้องได้ `1080,1920` (แนวนอนใช้ 1920x1080)

## ผลลัพธ์ที่ต้องได้

- [ ] `video/script.md`
- [ ] `video/orderbot.mp4` ความละเอียด 1080p ขึ้นไป
- [ ] เปิดดูกันทั้งห้อง แล้วโหวตคลิปที่อธิบายเข้าใจที่สุด
