# Lab 03 — เอกสาร Dev และรายงาน (45 นาที)

**เป้าหมาย:** ให้ AI ทำเอกสารที่ Dev ต้องส่งทุกโครงการจาก demo-shop: README, เอกสารสถาปัตยกรรมพร้อมแผนภาพ และรายงานความก้าวหน้าเป็น PDF คนตรวจแค่เนื้อหา

## เครื่องมือที่ใช้

| งานเอกสาร | Skill / เครื่องมือ | ผลลัพธ์ |
|---|---|---|
| README, เอกสารสถาปัตยกรรม | DeepSeek ผ่าน Claude Code | Markdown |
| แผนภาพ | `diagram-design` | SVG / PNG |
| รายงานส่งมอบงวดงาน, ความก้าวหน้า, Test report | `report-writing` | PDF A4 มีปก สารบัญ ตาราง Gantt เลขหน้า |
| Spec และ ADR | `grill-with-docs` → `to-spec` | CONTEXT.md, ADR, spec (Lab 06) |
| Word / Excel ให้ลูกค้า | `docx`, `xlsx` | .docx / .xlsx |
| เอกสาร API | `postman:api-documentation` | เอกสารจาก collection หรือ OpenAPI |

## ขั้นที่ 1 — README จากโค้ดจริง

เปิด Claude Code (ใช้ DeepSeek) ใน `sample-project/` แล้วสั่ง:

```
อ่านทุกไฟล์ใน project นี้ แล้วเขียน docs/README-generated.md สำหรับ Dev คนใหม่:
1) project นี้ทำอะไร 2) วิธีติดตั้งและรัน 3) โครงสร้างโฟลเดอร์ 4) วิธีรันเทสต์และ eval
ใช้เฉพาะข้อมูลที่เห็นในโค้ด ห้ามเดาฟีเจอร์ที่ไม่มี ภาษาไทย ไม่เกิน 1 หน้า
```

ตรวจ: มีอะไรที่ AI เขียนแต่โค้ดไม่มีจริงไหม ขีดฆ่าทิ้ง

## ขั้นที่ 2 — เอกสารสถาปัตยกรรม + แผนภาพ

```
เขียน docs/architecture.md อธิบายการไหลของข้อมูลตั้งแต่แชทลูกค้า → orderbot/extract.py → llm.py → gateway → DeepSeek → JSON ออร์เดอร์ → cart/total.py
แล้วใช้ skill diagram-design วาดแผนภาพ data flow ของเส้นทางนี้ บันทึกเป็น docs/architecture.svg
```

ตรวจแผนภาพ: ลูกศรตรงกับโค้ดจริงไหม มีกล่องที่ไม่มีอยู่จริงไหม

## ขั้นที่ 3 — รายงานความก้าวหน้าเป็น PDF

ใช้ประวัติงานจริงของ repo เป็นวัตถุดิบ:

```bash
git log --oneline -20 > docs/gitlog.txt
```

```bash
gh issue list --state all --limit 20 > docs/issues.txt
```

แล้วสั่ง:

```
ใช้ skill report-writing ทำรายงานความก้าวหน้าประจำเดือนของ demo-shop จาก docs/gitlog.txt และ docs/issues.txt
มีปก สารบัญ สรุปผู้บริหาร ตารางงานที่เสร็จ/ค้าง และแผนเดือนหน้าแบบ Gantt
ตัวเลขทุกตัวต้องนับได้จากไฟล์ที่ให้ ถ้าไม่มีข้อมูลให้เว้นเป็น [ระบุ] ห้ามเดา
บันทึกเป็น docs/progress-report.pdf
```

## ขั้นที่ 4 — ตรวจกับเพื่อน

แลกรายงานกัน แล้วเช็ก 3 อย่างนี้ทีละตัว:

- [ ] ตัวเลขทุกตัวนับได้จริงจาก git log / issue
- [ ] ชื่อคน ชื่อระบบ วันที่ ถูกต้อง
- [ ] ไม่มีประโยคที่ AI แต่งเพิ่มเกินข้อมูล (AI ชอบเติม "ระบบมีเสถียรภาพสูง" ทั้งที่ไม่มีหลักฐาน)

## ผลลัพธ์ที่ต้องได้

- [ ] `docs/README-generated.md`
- [ ] `docs/architecture.md` + `docs/architecture.svg`
- [ ] `docs/progress-report.pdf` ที่ผ่านการตรวจตัวเลขแล้ว

## ใช้กับงานจริง

รายงานส่งมอบงวดงานตาม TOR ใช้ `report-writing` วิธีเดียวกัน ป้อนเนื้อหาจาก spec, ผลเทสต์ และ issue ของโครงการ ข้อมูลลูกค้าให้ประมวลผลผ่าน DeepSeek ของบริษัทเท่านั้น
