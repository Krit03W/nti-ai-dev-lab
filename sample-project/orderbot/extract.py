"""อ่านแชตลูกค้า (สไตล์ LINE) แล้วสกัดเป็นคำสั่งซื้อแบบ JSON"""

import json
import re
from pathlib import Path

CATALOG_PATH = Path(__file__).with_name("catalog.json")

SYSTEM_PROMPT = """คุณคือผู้ช่วยร้านค้าออนไลน์ อ่านบทสนทนาลูกค้าแล้วสรุปเป็นคำสั่งซื้อ

ตอบเป็น JSON object เท่านั้น ห้ามมีข้อความอื่นนอก JSON และต้องมีคีย์ครบ 4 คีย์นี้:
{
  "items": [{"sku": "รหัสสินค้า", "qty": จำนวนเต็ม, "size": "ขนาด หรือ null"}],
  "province": "จังหวัดที่ลูกค้าให้ส่ง หรือ null",
  "paid_claimed": true หรือ false (ลูกค้าบอกว่าโอนเงินแล้วหรือไม่),
  "needs_human": true หรือ false (มีข้อร้องเรียน, ข้อความไม่ชัดเจน, หรือขอคืนเงิน)
}

กฎ:
- ใช้ได้เฉพาะ sku ที่ปรากฏในแคตตาล็อกด้านล่างเท่านั้น ห้ามสร้าง sku ขึ้นเอง
- ถ้าไม่แน่ใจว่าลูกค้าต้องการสินค้าไหน จำนวนเท่าไหร่ หรือขนาดไหน ให้ตั้ง needs_human เป็น true
- ถ้าลูกค้าไม่ได้สั่งซื้อ (เช่นถามคำถามอย่างเดียว) ให้ items เป็น []
- ห้ามเดาข้อมูลที่ลูกค้าไม่ได้พูดถึง ให้ใช้ null หรือ false แทน

แคตตาล็อกสินค้า:
"""


def load_catalog():
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def build_messages(chat_text, catalog):
    """สร้าง messages สำหรับเรียก LLM โดยฝังแคตตาล็อกไว้ใน system prompt"""
    catalog_text = json.dumps(catalog, ensure_ascii=False, indent=2)
    return [
        {"role": "system", "content": SYSTEM_PROMPT + catalog_text},
        {"role": "user", "content": chat_text},
    ]


def parse_json(text):
    """ดึง JSON object จากข้อความที่โมเดลตอบ (ทนต่อ ```json fence และข้อความหุ้ม)"""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("ข้อความตอบกลับว่างเปล่า")

    cleaned = re.sub(r"```[a-zA-Z]*", "", text).strip()  # ตัด ```json และ ``` ออก
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end < start:
        raise ValueError(f"ไม่พบ JSON object ในข้อความ: {text[:100]!r}")

    try:
        data = json.loads(cleaned[start : end + 1])
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSON ไม่ถูกต้อง: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("ผลลัพธ์ต้องเป็น JSON object")
    return data


def extract_order(chat_text):
    """เรียก LLM เพื่อสกัดคำสั่งซื้อจากข้อความแชต แล้วคืนเป็น dict"""
    import llm  # import ตอนใช้ เพื่อให้เทสต์ไม่ต้องพึ่ง openai หรือค่า env

    catalog = load_catalog()
    messages = build_messages(chat_text, catalog)
    reply = llm.chat(messages, json_mode=True)
    return parse_json(reply)
