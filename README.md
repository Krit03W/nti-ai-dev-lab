# NTI AI Dev Lab — คู่มือ Lab สำหรับทีม Dev

คู่มือ Lab ประกอบการอบรม **"AI สำหรับทีม Dev"** (Onsite 2 วัน) ทุก Lab ใช้ project ตัวอย่างเดียวกันคือ [`sample-project/`](sample-project/) ร้านค้าออนไลน์จำลองชื่อ **demo-shop** จึงเห็นภาพต่อกันทั้งหมด ตั้งแต่เรียกโมเดล แก้บั๊ก ทำเอกสาร ทำสไลด์ ทำคลิป จนถึงทำ Product และเว็บที่ deploy จริง

หลักที่ใช้ตลอดคู่มือ:

> **DeepSeek ลงมือทำ · Claude คิดและตรวจ · Codex ดูภาพและเป็นความเห็นที่สอง**
>
> ข้อมูลลูกค้าไปที่ DeepSeek ที่ host เองบน B200 เท่านั้น ส่วน Claude และ Codex บนคลาวด์ได้แค่โค้ดที่ไม่มีข้อมูลลับ

```
                    ┌───────────────── เครื่อง Dev ─────────────────┐
                    │  Claude Code · Codex CLI · Python · ds/agyw/cx  │
                    └───────┬──────────────────────────────┬─────────┘
          ข้อมูลลูกค้า + โค้ด │                              │ เฉพาะโค้ดที่ไม่ลับ
     ┌──────────── Server บริษัท (on-prem) ────────┐   ┌──── คลาวด์ (Subscription) ────┐
     │ LiteLLM gateway → DeepSeek V4.1 Flash → B200 │   │  Claude (Anthropic)            │
     │ key ต่อคน · rate-limit · ดู usage            │   │  Codex (OpenAI)                │
     └──────────────────────────────────────────────┘   └────────────────────────────────┘
```

**ดูสไลด์ออนไลน์:** https://krit03w.github.io/nti-ai-dev-lab/slides/

## ใน repo นี้มีอะไร

| โฟลเดอร์ | คืออะไร |
|---|---|
| [`docs/curriculum.md`](docs/curriculum.md) | เอกสารหลักสูตรฉบับเต็ม: เป้าหมาย, เลือกเครื่องมือ, 7 Module, ตาราง 2 วัน, สิ่งที่ต้องเตรียม |
| [`slides/`](slides/) | สไลด์ 25 หน้า: `index.html` (โหลดแล้วเปิดใน browser ได้เลย), `speaker-notes.md`, และไฟล์ต้นฉบับใน `source/` |
| [`labs/`](labs/) | คู่มือ Lab 00–08 |
| [`sample-project/`](sample-project/) | project ตัวอย่าง demo-shop ที่ใช้ทุก Lab |
| [`templates/brief.md`](templates/brief.md) | แม่แบบ brief สำหรับสั่งงาน AI |

## ลำดับ Lab

| Lab | หัวข้อ | เวลา | ใช้ในวัน | ผลลัพธ์ที่ต้องได้ |
|---|---|---|---|---|
| [00](labs/00-setup.md) | เตรียมเครื่อง | ก่อนอบรม | — | ติดตั้งครบ รันเทสต์ได้ |
| [01](labs/01-deepseek.md) | เรียก DeepSeek ของบริษัท | 40 นาที | วัน 1 เช้า | `ping.py` ตอบ pong, ผล eval แชทไทย |
| [08](labs/08-safety.md) | ความปลอดภัยและข้อมูล | 30 นาที | วัน 1 เช้า | แบบฝึก "ใส่ AI ได้ไหม?" ครบ 8 ข้อ |
| [02](labs/02-manager-worker.md) | Manager-Worker: brief และตรวจผล | 30 นาที | วัน 1 บ่าย | แก้บั๊ก `cart/total.py` ด้วย AI, เทสต์ผ่าน |
| [06](labs/06-product.md) | ทำ Product: spec → tickets → TDD → review | 60 นาที | วัน 1 บ่าย | issue 3 ใบ + 1 ticket ที่ review แล้ว |
| [03](labs/03-docs.md) | เอกสาร Dev และรายงาน | 45 นาที | วัน 2 เช้า | README, เอกสารสถาปัตยกรรม, รายงาน PDF |
| [04](labs/04-slides.md) | สไลด์ (pptx, Canva, Figma) | 30 นาที | วัน 2 เช้า | สไลด์สรุปผู้บริหาร 8 หน้า |
| [07](labs/07-website.md) | ทำเว็บไซต์ + deploy | 45 นาที | วัน 2 เช้า | landing page ขึ้นออนไลน์ |
| [05](labs/05-video.md) | ทำคลิปวิดีโอ | 45 นาที | วัน 2 บ่าย | คลิป 45 วินาที MP4 1080p |

ตัวเลข Lab เรียงตามหัวข้อในหลักสูตร ส่วนตารางด้านบนเรียงตามลำดับที่ใช้จริงในวัน Onsite

## Project ตัวอย่าง: demo-shop

```
sample-project/
├── CLAUDE.md            กติกาของ repo ที่ AI ทุกตัวอ่าน
├── .env.example         ค่าเชื่อมต่อ gateway (คัดลอกเป็น .env)
├── llm.py               client กลางแบบ OpenAI-compatible
├── ping.py              เช็กการเชื่อมต่อ
├── cart/total.py        คำนวณยอดตะกร้า (มีบั๊กจงใจ ใช้ใน Lab 02)
├── orderbot/            แปลงแชทลูกค้าภาษาไทยเป็นออร์เดอร์ JSON (Lab 01)
├── data/chats.jsonl     แชทจำลอง 15 เคส พร้อมคำตอบที่ถูก
├── eval_chat.py         วัดความแม่นของโมเดลบนแชทไทย
└── tests/               pytest (ตั้งใจให้ fail 1 เคสจนกว่าจะทำ Lab 02)
```

ข้อมูลทั้งหมดใน project นี้เป็นข้อมูลจำลอง ไม่มีชื่อ เบอร์ หรือบัญชีจริง

## เริ่มเลย

```bash
git clone https://github.com/Krit03W/nti-ai-dev-lab.git
```

```bash
cd nti-ai-dev-lab/sample-project && python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

แล้วทำตาม [Lab 00](labs/00-setup.md)

## ส่วนที่ผู้สอนต้องเตรียม

- API key DeepSeek รายคนบน LiteLLM gateway พร้อม rate-limit (แจกทีละคน ห้ามแจกในแชทกลุ่ม)
- URL ของ gateway (ไม่ใส่ไว้ใน repo นี้)
- สิทธิ์ Canva และ Figma connector สำหรับ Lab 04 และ 07
- subdomain ทดสอบสำหรับ deploy ใน Lab 07

## Repo ที่เกี่ยวข้อง

- [krit-engineer-skills](https://github.com/Krit03W/krit-engineer-skills) — ชุด Skill ทำ Product (grill-with-docs, to-spec, to-tickets, implement, code-review, unslop, security-audit)
- [Claude-Manager](https://github.com/Krit03W/Claude-Manager) — ให้ Claude เป็นหัวหน้า สั่งงาน worker `ds` / `agyw` / `cx`
- [ai-vibe-training](https://github.com/Krit03W/ai-vibe-training) — คู่มือ Workshop พื้นฐาน และแบบฝึก AI Safety
