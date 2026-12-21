# Lab 07 — ทำเว็บไซต์ และ deploy จริง (45 นาที)

**เป้าหมาย:** ทำ landing page แนะนำ demo-shop (หรือ Product จาก Lab 06) ที่ไม่ดูเหมือน AI ทำ แล้วขึ้นออนไลน์บน subdomain ทดสอบของบริษัท

## ขั้นตอน

1. **Design ก่อน** — Figma MCP ดึง frame มาเป็นโค้ด หรือใช้ skill `frontend-design` กำหนดทิศทางภาพ
2. **สร้าง** — Next.js โดย DeepSeek เขียนโค้ด Claude ดูโครงสร้าง
3. **unslop** — ไล่แก้หน้าตาแบบ AI
4. **ตรวจ** — เปิดดูทั้งมือถือและเดสก์ท็อป
5. **Deploy** — Vercel สำหรับเดโม หรือ Nginx + Certbot + Cloudflare บน server บริษัท

## ขั้นที่ 1 — กำหนดทิศทาง

```
ใช้ skill frontend-design ช่วยกำหนดทิศทางภาพของ landing page สำหรับ demo-shop
ร้านเสื้อผ้าออนไลน์ที่มีบอทอ่านแชท LINE เป็นออร์เดอร์ กลุ่มลูกค้า: แม่ค้าออนไลน์
ขอ: โทนสี 1 ชุด ฟอนต์ไทย 1 คู่ และโครงหน้า 5 ส่วน ไม่ต้องเขียนโค้ด
```

## ขั้นที่ 2 — สร้างเว็บ

```bash
npx create-next-app@latest web --ts --tailwind --app --eslint --use-npm --yes
```

แล้วใน Claude Code (DeepSeek) ที่โฟลเดอร์ `web/`:

```
สร้าง landing page ตามทิศทางในขั้นที่ 1 ที่ app/page.tsx
ส่วนที่ต้องมี: hero, ปัญหา, วิธีทำงาน 3 ขั้น, ตัวอย่างแชท→ออร์เดอร์ (ใช้เคสจาก ../sample-project/data/chats.jsonl 1 เคส), ปุ่มติดต่อ
ข้อความภาษาไทย ห้ามใส่ตัวเลขหรือรีวิวลูกค้าที่แต่งขึ้น
```

```bash
cd web && npm run dev
```

## ขั้นที่ 3 — unslop

```
/unslop
```

หน้าตาแบบ AI ที่ต้องหายไป: ไล่สีม่วง · การ์ดเรืองแสง · ตัวหนังสือไล่สี · emoji เป็น label · ป้าย "New ✨" · จุดกะพริบ · ระยะห่างไม่เท่ากัน

แคปหน้าจอก่อนและหลัง unslop เก็บไว้เทียบ

## ขั้นที่ 4 — ตรวจบนมือถือ

เปิด DevTools โหมดมือถือ (หรือขนาด 375px) เช็ก: ตัวหนังสือไม่ล้น ปุ่มกดได้ รูปไม่แตก

## ขั้นที่ 5 — Deploy

**ทางเลือก A — Vercel (เดโม/ภายใน)**

```bash
cd web && npx vercel --yes
```

**ทางเลือก B — server บริษัท (งานลูกค้าที่ต้อง on-prem)**

ทำตามคู่มือ [07_DEPLOY_CLOUDFLARE ของ ai-vibe-training](https://github.com/Krit03W/ai-vibe-training) โดยสั่ง AI ช่วย:

```
build Next.js ใน web/ เป็น static export แล้วเขียนคำสั่งตั้ง Nginx เสิร์ฟที่ <subdomain ทดสอบ> พร้อม Certbot
ขอเป็นคำสั่งทีละบรรทัด อธิบายสั้น ๆ ว่าแต่ละบรรทัดทำอะไร ห้ามรันเอง
```

อ่านทุกคำสั่งก่อนรันบน server

## ผลลัพธ์ที่ต้องได้

- [ ] เว็บรันได้ใน `web/`
- [ ] ภาพก่อน/หลัง unslop
- [ ] URL ที่เปิดจากมือถือได้
