# demo-shop (project ตัวอย่าง)

ร้านเสื้อผ้าออนไลน์จำลองที่ขายผ่านแชท ใช้เป็นโจทย์เดียวกันในทุก Lab ของ [NTI AI Dev Lab](../README.md)

- **orderbot** อ่านแชทลูกค้าภาษาไทยแล้วแปลงเป็นออร์เดอร์ JSON ด้วย DeepSeek ของบริษัท
- **cart** คำนวณยอดตะกร้า ส่วนลด และค่าส่ง (มีบั๊กจงใจ 1 จุดสำหรับ Lab 02)

## ติดตั้ง

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

```bash
cp .env.example .env
```

ใส่ค่า gateway และ key ที่ได้จากผู้สอนใน `.env`

## ใช้งาน

| คำสั่ง | ทำอะไร | ใช้ใน |
|---|---|---|
| `python3 -m pytest -q` | รันเทสต์ (ไม่เรียกโมเดล) | ทุก Lab |
| `python3 ping.py` | เช็กการเชื่อมต่อ gateway | Lab 01 |
| `python3 eval_chat.py --limit 5` | วัดความแม่นบนแชทไทย | Lab 01 |

ก่อนทำ Lab 02 เทสต์จะ fail 1 เคส (`test_stacked_discounts_never_negative`) เป็นเรื่องตั้งใจ

## รูปแบบออร์เดอร์ที่ orderbot ตอบ

```json
{
  "items": [{"sku": "TS-001", "qty": 2, "size": "M"}],
  "province": "นนทบุรี",
  "paid_claimed": true,
  "needs_human": false
}
```

- `paid_claimed` = ลูกค้า **บอกว่า** โอนแล้ว (ยังไม่ได้ตรวจว่าโอนจริง)
- `needs_human` = แชทกำกวม ร้องเรียน หรือขอคืนเงิน ต้องให้คนดู

ข้อมูลทั้งหมดเป็นข้อมูลจำลอง กติกาสำหรับ AI อยู่ใน [CLAUDE.md](CLAUDE.md)
