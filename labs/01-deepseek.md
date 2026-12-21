# Lab 01 — เรียก DeepSeek ของบริษัท (40 นาที)

**เป้าหมาย:** เรียก DeepSeek V4.1 Flash ที่ host บน B200 ได้ 3 ทาง (สคริปต์ Python, OpenAI SDK, Claude Code) แล้ววัดความแม่นบนแชทภาษาไทยด้วยตัวเอง

**ใช้ไฟล์:** `sample-project/llm.py`, `ping.py`, `orderbot/`, `data/chats.jsonl`, `eval_chat.py`

## รู้ก่อนเริ่ม

| ด้าน | ค่า | แปลว่า |
|---|---|---|
| สถาปัตยกรรม | MoE 552B ใช้จริง 8B (อ่าน) / 16B (ตอบ) | ถูกและเร็วต่อคำขอ |
| Context | 1M token | ใส่ทั้ง repo ขนาดกลางได้ |
| ความเร็ว | ~207 tokens/วินาที | ใช้ในแชทตอบทันทีได้ |
| ตอบมั่ว | AA-Omniscience Hallucination Rate 96.5% | **ต้องป้อนข้อมูลให้เสมอ ห้ามถามความรู้ทั่วไป** |
| Input | ข้อความ + รูปภาพ | ไม่รับเสียง/วิดีโอ ไม่สร้างภาพ |

API เป็นแบบ OpenAI-compatible ทุกอย่างวิ่งผ่าน LiteLLM gateway ของบริษัท (key ต่อคน, rate-limit, ดู usage ได้)

## ขั้นที่ 1 — ใส่ค่าใน .env

แก้ `sample-project/.env` ด้วยค่าที่ผู้สอนแจก:

```
DEEPSEEK_BASE_URL=https://<gateway ของบริษัท>/v1
DEEPSEEK_API_KEY=<key ของคุณ>
DEEPSEEK_MODEL=DeepSeek-V4.1-Flash-1017
```

## ขั้นที่ 2 — เช็กการเชื่อมต่อ

```bash
python3 ping.py
```

ต้องเห็นชื่อโมเดล คำตอบ `pong` และเวลาที่ใช้ ถ้าขึ้น 401 แปลว่า key ผิด ถ้า connection error ให้เช็ก URL และ Wi-Fi ว่าเข้า gateway ได้

## ขั้นที่ 3 — เรียกด้วย OpenAI SDK เอง

เปิด Python แล้วลองเอง (นี่คือสิ่งที่ `llm.py` ทำอยู่ข้างใน):

```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(base_url=os.environ["DEEPSEEK_BASE_URL"], api_key=os.environ["DEEPSEEK_API_KEY"])
r = client.chat.completions.create(
    model=os.environ["DEEPSEEK_MODEL"],
    messages=[{"role": "user", "content": "สรุปไฟล์นี้ใน 3 บรรทัด:\n" + open("cart/total.py").read()}],
    temperature=0,
)
print(r.choices[0].message.content)
```

สังเกต: เราป้อนโค้ดให้มันอ่าน ไม่ได้ถามความรู้ลอย ๆ นี่คือวิธีใช้ DeepSeek ที่ถูก

## ขั้นที่ 4 — ใช้ Claude Code โดยมี DeepSeek เป็นโมเดล

Claude Code คุยกับ gateway ได้โดยตรง ตั้งค่าใน terminal นี้ (ไม่ต้องใส่ `/v1`):

```bash
export ANTHROPIC_BASE_URL=https://<gateway ของบริษัท>
export ANTHROPIC_API_KEY=<key ของคุณ>
export ANTHROPIC_MODEL=DeepSeek-V4.1-Flash-1017
export ANTHROPIC_DEFAULT_SONNET_MODEL=DeepSeek-V4.1-Flash-1017
export ANTHROPIC_DEFAULT_HAIKU_MODEL=DeepSeek-V4.1-Flash-1017
claude
```

ลองสั่งใน Claude Code:

```
อ่าน orderbot/extract.py แล้วอธิบายว่า prompt บอกโมเดลให้ตอบ JSON แบบไหน ตอบไม่เกิน 8 บรรทัด
```

ถ้าใช้ Claude-Manager อยู่แล้ว คำสั่ง `ds` ทำขั้นนี้ให้อัตโนมัติ (Lab 02)

## ขั้นที่ 5 — วัดความแม่นบนแชทไทย

```bash
python3 eval_chat.py --limit 5
```

แล้วรันเต็ม:

```bash
python3 eval_chat.py
```

ดูผลใน `results/eval-*.json` แล้วคุยกับเพื่อนข้าง ๆ:

1. เคสไหนพลาด พลาดที่ field ไหน (items, province, paid_claimed, needs_human)
2. พลาดเพราะ prompt ไม่ชัด เพราะแชทกำกวม หรือเพราะโมเดลเดา
3. ลองแก้ system prompt ใน `orderbot/extract.py` 1 จุด แล้วรันใหม่ คะแนนดีขึ้นไหม

## ผลลัพธ์ที่ต้องได้

- [ ] `ping.py` ตอบ pong
- [ ] เรียกผ่าน OpenAI SDK ได้
- [ ] Claude Code ทำงานโดยใช้ DeepSeek ได้
- [ ] มีไฟล์ผล eval และรู้ว่าเคสไหนพลาดเพราะอะไร

## เสร็จก่อน ทำต่อ

- เปิดโหมดคิด (thinking) แล้วรัน eval เทียบ: แม่นขึ้นไหม ช้าลงและกิน token มากขึ้นเท่าไร
- เพิ่มแชทเคสยากของงานจริง (ปิดบังชื่อและเบอร์ก่อน) ลง `data/chats.jsonl` อีก 5 เคส
