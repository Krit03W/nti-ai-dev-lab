# Lab 00 — เตรียมเครื่องก่อนวันอบรม

ทำให้เสร็จก่อนวัน Onsite ใช้เวลาประมาณ 30 นาที ถ้าติดตรงไหนให้แจ้งผู้สอนล่วงหน้า

## 1. โปรแกรมที่ต้องมี

| โปรแกรม | เช็กด้วยคำสั่ง | หมายเหตุ |
|---|---|---|
| Git | `git --version` | |
| Python 3.10 ขึ้นไป | `python3 --version` | |
| Node.js 20 ขึ้นไป | `node --version` | ใช้กับ Claude Code, Skill และ Lab 05/07 |
| Claude Code | `claude --version` | ติดตั้ง: `npm install -g @anthropic-ai/claude-code` |
| Codex CLI | `codex --version` | ติดตั้ง: `npm install -g @openai/codex` (ถ้าบริษัทให้ subscription) |
| GitHub CLI | `gh --version` | ใช้ใน Lab 06 สร้าง issue |
| ffmpeg | `ffmpeg -version` | ใช้ใน Lab 05 render คลิป |

## 2. ดึง repo และติดตั้ง

```bash
git clone https://github.com/Krit03W/nti-ai-dev-lab.git
```

```bash
cd nti-ai-dev-lab/sample-project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. รันเทสต์ครั้งแรก

```bash
python3 -m pytest -q
```

ผลที่ถูกต้องคือ **ผ่านทั้งหมด ยกเว้น 1 เคส** คือ `test_stacked_discounts_never_negative` ไม่ต้องแก้ตอนนี้ นี่คือโจทย์ของ Lab 02

## 4. เตรียมไฟล์ .env

```bash
cp .env.example .env
```

ค่าใน `.env` ยังเป็นตัวอย่าง วันอบรมผู้สอนจะแจก URL ของ gateway และ API key ส่วนตัวให้ทีละคน

- ห้าม commit ไฟล์ `.env` (มีใน `.gitignore` แล้ว)
- ห้ามวาง key ในแชท ใน prompt หรือใน issue

## 5. ติดตั้ง Skill ของทีม

```bash
npx skills@latest add Krit03W/krit-engineer-skills
```

เลือก agent ที่ใช้ (Claude Code และ/หรือ Codex) แล้วเลือก skill ทั้งหมด

## เช็กลิสต์ก่อนวันอบรม

- [ ] ทุกคำสั่งในตารางข้อ 1 ตอบเลขเวอร์ชัน
- [ ] `pytest` ผ่านทั้งหมดยกเว้น 1 เคส
- [ ] มีไฟล์ `.env` (ค่าตัวอย่างก็ได้)
- [ ] ติดตั้ง Skill แล้ว
- [ ] ล็อกอิน `gh auth login` แล้ว
