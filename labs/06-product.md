# Lab 06 — ทำ Product: ไอเดีย → spec → tickets → TDD → review (60 นาที, กลุ่ม 2–3 คน)

**เป้าหมาย:** เพิ่มฟีเจอร์จริงให้ demo-shop โดยเดินตามขั้นตอนมาตรฐานของทีม ทุกขั้นทิ้งไฟล์หรือ issue ไว้ให้คนอื่นรับงานต่อได้ ต่างจาก vibe coding ที่สั่งตามความรู้สึก

## ขั้นตอนมาตรฐาน

1. `grill-with-docs` — AI ซักคำถามจนรู้ว่าจะทำอะไร บันทึกคำศัพท์กลางใน `CONTEXT.md` และการตัดสินใจใน ADR
2. `to-spec` — สรุปเป็น spec พร้อม acceptance criteria
3. `to-tickets` — แตก spec เป็น GitHub issue แบบ vertical slice ที่ทำแยกกันได้
4. `implement` + `tdd` — ทำทีละ ticket เขียนเทสต์ก่อน (red → green → refactor) **DeepSeek ทำ**
5. `code-review` — ตรวจ diff เทียบ spec ไม่ผ่านกลับข้อ 4 **Claude ตรวจ**
6. `security-audit` — ตรวจก่อนส่งลูกค้า

งานใหญ่ที่ยังไม่ชัดเริ่มด้วย `wayfinder` · ไอเดียที่ต้องพิสูจน์ก่อนใช้ `prototype` · backlog หลาย ticket ใช้ `work-on-issues`

## โจทย์ (เลือก 1 ข้อ)

| โจทย์ | ไฟล์ที่น่าจะแตะ |
|---|---|
| **A.** คูปองส่วนลดที่มีวันหมดอายุและยอดขั้นต่ำ | `cart/` |
| **B.** คิดค่าส่งตามจังหวัดจากผล orderbot (กรุงเทพฯ/ปริมณฑล/ต่างจังหวัด) | `cart/`, `orderbot/` |
| **C.** สรุปออร์เดอร์เป็นข้อความยืนยันส่งกลับลูกค้า (ไม่ส่งจริง แค่สร้างข้อความ) | `orderbot/` |
| **D.** ฟีเจอร์เล็กจากงานจริงของบริษัท (ไม่มีข้อมูลลูกค้าใน repo) | — |

## ขั้นที่ 1 — Fork แล้วเตรียม repo กลุ่ม

```bash
gh repo fork Krit03W/sti-ai-dev-lab --clone --remote
```

ทำงานบน branch ของกลุ่ม:

```bash
git switch -c feature/<ชื่อกลุ่ม>
```

## ขั้นที่ 2 — grill-with-docs (15 นาที)

ใน Claude Code ที่ `sample-project/`:

```
/grill-with-docs อยากเพิ่มฟีเจอร์ <โจทย์ของกลุ่ม> ให้ demo-shop
```

ตอบคำถามของ AI สั้น ๆ ทีละข้อ อย่าติดเกิน 15 นาที เป้าคือได้ `CONTEXT.md` และ ADR

## ขั้นที่ 3 — to-spec และ to-tickets (10 นาที)

```
/to-spec
```

อ่าน spec แล้วแก้ด้วยมือถ้าไม่ตรง แล้ว:

```
/to-tickets
```

ต้องได้ **issue อย่างน้อย 3 ใบ** บน GitHub ของ fork กลุ่ม

## ขั้นที่ 4 — implement ด้วย DeepSeek (20 นาที)

เลือก issue 1 ใบ แล้วสั่งผ่าน `ds` (หรือ Claude Code ที่ตั้งเป็น DeepSeek):

```bash
ds -w -a "Bash(python3 -m pytest:*)" "ทำ issue #<เลข> ของ repo นี้แบบ TDD: เขียนเทสต์ที่ fail ก่อน แล้วเขียนโค้ดให้ผ่าน
อ่าน spec ใน docs/ และ CONTEXT.md ก่อน ห้ามแก้ไฟล์นอก sample-project/
เสร็จเมื่อ python3 -m pytest -q ผ่านทั้งหมด ตอบไม่เกิน 12 บรรทัด"
```

## ขั้นที่ 5 — review ด้วย Claude (10 นาที)

ใน Claude Code (โมเดล Claude):

```
/code-review
```

แก้ตามที่ review พบ (สั่ง ds อีกรอบพร้อมแนบข้อที่ต้องแก้) จนผ่าน แล้วเปิด PR:

```bash
gh pr create --fill
```

## นำเสนอกลุ่มละ 3 นาที

1. spec สั้น ๆ และ acceptance criteria
2. issue ที่แตกออกมา
3. diff ของ ticket ที่ทำ + ผลเทสต์
4. review เจออะไรบ้าง

## ผลลัพธ์ที่ต้องได้

- [ ] `CONTEXT.md` + ADR อย่างน้อย 1 ไฟล์
- [ ] spec พร้อม acceptance criteria
- [ ] issue ≥ 3 ใบ
- [ ] PR 1 อันที่เทสต์ผ่านและผ่าน code-review แล้ว
