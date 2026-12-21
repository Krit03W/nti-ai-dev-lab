# หลักสูตร AI สำหรับทีม Dev — NTI

ฉบับ 21 ธ.ค. 2026 · สไลด์ประกอบอยู่ที่ [`slides/`](../slides/) · คู่มือ Lab อยู่ที่ [`labs/`](../labs/)

## ภาพรวมและเป้าหมาย

หลักสูตรนี้สอน Dev ของ NTI ให้ทำงานกับ AI แบบ "มีหัวหน้าและลูกทีม": คนวางแผนและตรวจ AI ลงมือทำ โดยเริ่มจาก DeepSeek ที่เรา host เองบน B200 เป็นแรงงานหลัก แล้วใช้ Claude และ Codex เฉพาะงานที่ต้องคิดหนักหรือต้องใช้ภาพ

หลังจบหลักสูตร Dev แต่ละคนควรทำได้ 5 อย่างนี้:

1. เรียก DeepSeek ของบริษัทผ่าน API แบบ OpenAI-compatible และผ่าน Claude Code ได้เอง
2. เขียน brief ให้ AI ทำงานแล้วตรวจผลเป็น (อ่าน diff, รันเทสต์) ไม่เชื่อ AI ทั้งหมด
3. ใช้ Skill ทำเอกสาร Dev และรายงานส่งมอบงานเป็น PDF ได้ในครั้งเดียว
4. ทำสไลด์และคลิปวิดีโอสั้นอธิบายงานได้เอง โดยไม่ต้องรอฝ่ายกราฟิก
5. พาไอเดียไปถึง Product และเว็บไซต์ที่ deploy จริง ผ่านขั้นตอน spec → tickets → TDD → review

รูปแบบ: Onsite 2 วัน (วันแรก DeepSeek + การทำ Product, วันที่สองเอกสาร สไลด์ คลิป และเว็บ) ตามด้วยงานต่อยอด 2 สัปดาห์ที่แต่ละคนเอาไปใช้กับงานจริงของตัวเอง

วัสดุตั้งต้นที่มีอยู่แล้วและเอามาใช้ต่อได้ทันที:

- [krit-engineer-skills](https://github.com/Krit03W/krit-engineer-skills) — ชุด Skill สำหรับทำ Product ด้วย AI (ใช้ได้กับ Claude Code / Codex / Cursor)
- [Claude-Manager](https://github.com/Krit03W/Claude-Manager) — ให้ Claude เป็นหัวหน้า สั่งงาน DeepSeek / Gemini / Codex
- [ai-vibe-training](https://github.com/Krit03W/ai-vibe-training) — คู่มือ Workshop 1 วันที่เคยสอนแล้ว (Prompt, Vibe Coding, สื่อ, Safety, RAG, Deploy)
- [sample-project](../sample-project/) — project ตัวอย่าง demo-shop ที่ใช้ทุก Lab

## เครื่องมือ 3 ตัวและใช้ตัวไหนเมื่อไร

กฎหลัก: งานประจำและงานที่มีข้อมูลบริษัทหรือลูกค้าไปที่ DeepSeek ของเราก่อน เพราะข้อมูลไม่ออกนอกบ้านและไม่เสียโควตา ส่วน Claude กับ Codex เก็บไว้ใช้กับงานที่ต้องวางแผน ตัดสินใจ หรือใช้ภาพ

| เครื่องมือ | อยู่ที่ไหน | เก่งเรื่อง | ไม่ควรใช้กับ | ค่าใช้จ่าย |
| --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash (host เองบน B200) | Server บริษัท ผ่าน LiteLLM gateway | เขียน/แก้โค้ด, งานซ้ำปริมาณมาก, ดึงข้อมูลเป็น JSON, ร่างเอกสาร, context 1M token | ถามความรู้ทั่วไปโดยไม่ป้อนข้อมูลให้ (ตอบมั่วสูง) | ค่าไฟ + เครื่อง ไม่คิดต่อ token |
| Claude Code (Opus / Sonnet) | Subscription ต่อคน | วางแผน, ออกแบบสถาปัตยกรรม, debug ยาก, ตรวจงาน, เป็นหัวหน้าสั่งงานตัวอื่น | งานจำนวนมากที่ทำซ้ำ (เปลืองโควตา) | Subscription รายเดือน |
| Codex CLI (GPT) | Subscription ChatGPT | งานโค้ดยาก, อ่านภาพ/ภาพหน้าจอ, สร้างภาพ, ความเห็นที่สองจากโมเดลคนละค่าย | คำถามเล็ก ๆ ทีละข้อ (~20k token ต่อครั้ง) | โควตา ChatGPT plan |
| Gemini (Antigravity) | Subscription Google | อ่าน/สรุป codebase หรือเอกสารยาว ๆ, ค้นหารอบแรก | งานที่ต้องเขียนไฟล์สำคัญ | Subscription Google |

ประโยคที่ให้ Dev จำ: **"DeepSeek ทำ, Claude คิดและตรวจ, Codex ดูภาพและเป็นความเห็นที่สอง"**

## Module 1: AI เบื้องต้น และ DeepSeek บน B200 (2 ชั่วโมง)

Module นี้ทำให้ Dev เข้าใจว่า LLM ทำงานอย่างไร และใช้ DeepSeek ของบริษัทได้ทันทีหลังจบชั่วโมง

### 1.1 พื้นฐานที่ต้องรู้ (30 นาที)

- LLM คือโมเดลทายคำถัดไป: เก่งเรื่องภาษาและโค้ด แต่ไม่รู้ว่าตัวเองรู้หรือไม่รู้
- Token และ context window: DeepSeek V4.1 Flash รับได้ 1M token พอใส่ทั้ง repo ขนาดกลาง
- โหมดคิด (thinking) กับโหมดไม่คิด: งานดึงข้อมูลใช้โหมดไม่คิด งานวิเคราะห์ยากค่อยเปิดโหมดคิด เพราะกิน token มากกว่า
- Agent คือ LLM ที่เรียก tool ได้ (อ่านไฟล์, รันคำสั่ง, เรียก API) และ MCP คือมาตรฐานเสียบ tool ให้ agent
- Skill คือไฟล์ SKILL.md ที่สอนวิธีทำงานเฉพาะเรื่องให้ agent ใช้ซ้ำได้ทั้งทีม

### 1.2 รู้จัก DeepSeek V4.1 Flash ที่เรา host (30 นาที)

| ด้าน | ค่า | ผลต่อการใช้งาน |
| --- | --- | --- |
| สถาปัตยกรรม | MoE 552B ใช้จริง 8B (อ่าน) / 16B (ตอบ) | ถูกและเร็วต่อคำขอ |
| ความเร็ว | ~207 tokens/วินาที (Artificial Analysis) | ใช้ในแชทตอบทันทีได้ |
| งานโค้ดและ agent | Terminal-Bench 2.1 = 90.6, DeepSWE = 74–77 | ใช้เป็นแรงงานเขียนโค้ดหลักได้ |
| รูปภาพ | รับข้อความและรูปได้ ไม่รับเสียง/วิดีโอ ไม่สร้างภาพ | งานสื่อต้องจับคู่กับ TTS และโมเดลภาพ |
| ตอบมั่ว | AA-Omniscience Hallucination Rate 96.5% | ต้องป้อนข้อมูลหรือให้เรียก tool เสมอ |
| License | MIT | ใช้เชิงพาณิชย์ได้ |

ตัวเลข benchmark มาจาก DeepSeek และเว็บรอง ยังไม่มีผลภาษาไทยจากภายนอก ชุดทดสอบใน sample-project คือการวัดของเราเอง

### 1.3 ทำไม host เองบน B200 (20 นาที)

- ข้อมูลลูกค้าและเอกสารภาครัฐไม่ออกนอกบริษัท ตอบโจทย์ TOR ที่ห้ามส่งข้อมูลออก
- ไม่คิดเงินต่อ token จึงให้ AI ทำงานซ้ำปริมาณมาก (สรุปเอกสาร, ตรวจคำขอ, รันเทสต์ซ้ำ) ได้ไม่อั้น
- B200 มีหน่วยความจำ HBM3e ประมาณ 192 GB ต่อใบ (ค่าประมาณ) โมเดล 552B ที่ FP8 ใช้ราว 550 GB จึงต้องกระจายหลายใบ และเหลือที่ให้ KV cache สำหรับผู้ใช้พร้อมกันหลายคน
- ทุกบริการเรียกผ่าน LiteLLM gateway จุดเดียว: แยก key ต่อคน ตั้ง rate-limit และดู usage ได้

```
                    ┌───────────────── เครื่อง Dev ─────────────────┐
                    │  Claude Code · Codex CLI · Python · ds/agyw/cx  │
                    └───────┬──────────────────────────────┬─────────┘
          ข้อมูลลูกค้า + โค้ด │                              │ เฉพาะโค้ดที่ไม่ลับ
     ┌──────────── Server บริษัท (on-prem) ────────┐   ┌──── คลาวด์ (Subscription) ────┐
     │ LiteLLM gateway → DeepSeek V4.1 Flash → B200 │   │  Claude · Codex                │
     └──────────────────────────────────────────────┘   └────────────────────────────────┘
```

ทุกคำขอจากเครื่อง Dev ที่มีข้อมูลลูกค้าวิ่งผ่าน gateway ไป DeepSeek บน B200 ในบริษัท ส่วน Claude และ Codex บนคลาวด์รับแค่โค้ดที่ไม่มีข้อมูลลับ

### 1.4 Lab: เรียก DeepSeek ของบริษัท (40 นาที)

ดู [Lab 01](../labs/01-deepseek.md)

## Module 2: วิธีทำงาน Manager-Worker และ Skill (1 ชั่วโมง)

Dev ทำหน้าที่หัวหน้างาน: วางแผน เขียน brief และตรวจผล ส่วนงานลงมือส่งให้ AI ที่เหมาะกับงาน ใช้ [Claude-Manager](https://github.com/Krit03W/Claude-Manager) เป็นตัวอย่างจริง

- คำสั่ง worker 3 ตัว: `ds` (DeepSeek, งานโค้ด), `agyw` (Gemini, อ่าน/สรุป), `cx` (Codex, งานยากและภาพ) — ค่าตั้งต้นอ่านอย่างเดียว ใส่ `-w` ถึงจะแก้ไฟล์ได้ และแก้ได้เฉพาะในโฟลเดอร์ปัจจุบัน
- Brief ที่ดีมี 4 ส่วน: เป้าหมาย, ไฟล์ที่เกี่ยวข้อง, ข้อห้าม, คำว่า "เสร็จ" คืออะไร (เช่น เทสต์ผ่าน) และขอคำตอบสั้น ๆ
- กฎการแบ่งงาน: ห้ามให้ 2 worker แก้ไฟล์เดียวกันพร้อมกัน และตรวจ diff ทุกครั้งก่อนบอกว่าเสร็จ
- Skill คืออะไร ติดตั้งยังไง (`npx skills@latest add Krit03W/krit-engineer-skills`) และตรวจ Skill จากภายนอกด้วย `skill-inspector` ก่อนติดตั้ง
- CLAUDE.md / AGENTS.md ของแต่ละ repo: เขียนกติกาของทีมครั้งเดียว AI ทุกตัวอ่านตาม

Lab: [Lab 02](../labs/02-manager-worker.md)

## Module 3: เอกสาร Dev และรายงาน

เป้าหมายคือให้ AI ทำเอกสารที่ Dev ต้องส่งทุกโครงการ ตั้งแต่ README จนถึงรายงานส่งมอบงวดงานตาม TOR โดยคนตรวจแค่เนื้อหา

| งานเอกสาร | Skill / เครื่องมือ | ผลลัพธ์ |
| --- | --- | --- |
| รายงานส่งมอบงวดงาน, รายงานความก้าวหน้า, Test report | `report-writing` | PDF A4 มีปก สารบัญ ตาราง Gantt เลขหน้าอัตโนมัติ |
| เอกสารสถาปัตยกรรมระบบ | Claude Code อ่าน repo + `diagram-design` | Markdown + แผนภาพ SVG/PNG |
| Spec และ ADR ก่อนเริ่มงาน | `grill-with-docs` → `to-spec` | CONTEXT.md, ADR, spec |
| เอกสาร Word / Excel ให้ลูกค้า | `docx`, `xlsx` | ไฟล์ .docx / .xlsx |
| ข้อมูลจำลองสำหรับเดโม/UAT | DeepSeek สร้างตามโครงข้อมูลจริง | Markdown / JSON |
| รีเสิร์ชก่อนตัดสินใจ | `research`, `deep-research` | รายงานพร้อมแหล่งอ้างอิง |
| เอกสาร API | `postman:api-documentation` | เอกสาร API จาก collection/OpenAPI |

Lab: [Lab 03](../labs/03-docs.md)

## Module 4: สไลด์

Dev ต้องทำสไลด์นำเสนองานลูกค้า อบรม และส่งมอบงานบ่อย สอน 3 ทางเลือกตามปลายทาง โดยให้ AI ทำเนื้อหาและโครง คนแก้คำและภาพสุดท้าย

| ปลายทาง | เครื่องมือ | เหมาะกับ |
| --- | --- | --- |
| ไฟล์ .pptx ส่งลูกค้า | Skill `pptx` + `theme-factory` (ธีมสี/ฟอนต์) | งานส่งมอบที่ลูกค้าต้องแก้ต่อเอง |
| Canva (ผ่าน Canva MCP connector) | Claude สร้าง/แก้ design ใน Canva ตาม brand kit | สไลด์การตลาด โปสเตอร์ งานที่ทีมอื่นแก้ต่อใน Canva |
| Figma (ผ่าน Figma MCP) | AI อ่าน frame / component จาก Figma แล้วเขียนโค้ดหรือสไลด์ตาม design จริง | Mockup หน้าจอ, สไลด์ที่ต้องตรงกับ UI จริง |
| สไลด์เว็บ / นำเสนอสด | Claude Artifacts (Slides) หรือ `hyperframes:slideshow` | แชร์ลิงก์ได้ ดาวน์โหลด .pptx/PDF ได้ |
| แผนภาพประกอบสไลด์ | `diagram-design` (architecture, flowchart, Gantt, sequence) | ภาพสถาปัตยกรรมและแผนงาน |

หลักที่สอน: เขียนโครงเรื่อง 1 ประโยคต่อสไลด์ก่อน แล้วค่อยสั่งทำสไลด์ และใช้ "แก้เฉพาะจุด" แทนการสั่งใหม่ทั้งชุด

Lab: [Lab 04](../labs/04-slides.md)

## Module 5: ทำคลิปวิดีโอ

คลิปที่ทำด้วย AI คือ "โค้ดที่ render เป็นวิดีโอ": AI เขียนบทและฉากเป็น HTML แล้ว HyperFrames render เป็น MP4 ทำให้ Dev ทำคลิปสาธิตระบบ คลิปสอนใช้งาน และคลิปเปิดตัว Product ได้เอง

| ขั้น | ใครทำ | Skill / เครื่องมือ |
| --- | --- | --- |
| บทและ hook, แบ่งซับ, prompt ภาพ | DeepSeek (ส่วน "สมอง") | `krit-video-edit` ขั้นเขียนบท |
| เสียงพากย์ | ElevenLabs หรือ edge-tts (ฟรี) | `genhaha-*`, ElevenLabs connector |
| ภาพประกอบ | Codex สร้างภาพ, Google Flow, หรือภาพหน้าจอจริงของระบบ | `media-use` |
| ประกอบฉากและ render | Claude Code / DeepSeek เขียนฉาก HTML | `hyperframes`, `hyperframes-registry` (~450 block สำเร็จรูป) |
| ตรวจเฟรมที่ render แล้ว | DeepSeek / Codex ดูภาพ | — |

แบบคลิปสำเร็จรูป: `product-video` (เปิดตัว), `genhaha-lesson` (คลิปสอน), `genhaha-presenter-explainer` (มีพิธีกร), `genhaha-free-style` (สีแบรนด์), `genhaha-three-3d` (ฉาก 3D), `hyperframes:figma` (จาก Figma)

มาตรฐานไฟล์: render ที่ 1080p ขึ้นไปเสมอ (แนวตั้ง 1080×1920, แนวนอน 1920×1080)

Lab: [Lab 05](../labs/05-video.md)

## Module 6: ทำ Product ตั้งแต่ไอเดียถึงโค้ดที่ review แล้ว

แทน "vibe coding" ตามความรู้สึก ทีมใช้ขั้นตอนมาตรฐานจาก [krit-engineer-skills](https://github.com/Krit03W/krit-engineer-skills) ทุกขั้นมีไฟล์หรือ issue เป็นหลักฐาน คนอื่นในทีมรับงานต่อได้

1. `grill-with-docs` — AI ซักคำถามจนรู้ว่าจะทำอะไร แล้วบันทึกคำศัพท์กลางใน CONTEXT.md และ ADR
2. `to-spec` — สรุปเป็น spec พร้อม acceptance criteria
3. `to-tickets` — แตก spec เป็น GitHub issue แบบ vertical slice ที่ทำแยกกันได้
4. `implement` + `tdd` — ทำทีละ ticket เขียนเทสต์ก่อน (red → green → refactor) งานนี้ให้ DeepSeek ทำเป็นหลัก
5. `code-review` — Claude ตรวจ diff เทียบกับ spec และมาตรฐานการออกแบบ ถ้าไม่ผ่านกลับไปข้อ 4
6. `security-audit` — ตรวจความปลอดภัยก่อนส่งลูกค้า โดยเฉพาะงานภาครัฐ

งานใหญ่ที่ยังไม่ชัด เริ่มด้วย `wayfinder` วางแผนหลาย session ส่วนไอเดียที่ต้องพิสูจน์ก่อน ใช้ `prototype` ทำตัวทิ้ง งาน backlog หลาย ticket ใช้ `work-on-issues`

Skill เฉพาะทางที่ทีมใช้บ่อย: `line-messaging-api` (LINE OA bot), `mcp-server-scaffold` (สร้าง MCP server), `rag-pipeline-review` (ตรวจระบบ RAG)

Lab: [Lab 06](../labs/06-product.md)

## Module 7: ทำเว็บไซต์

เว็บที่ AI ทำมักหน้าตาเหมือนกันหมด (ไล่สีม่วง การ์ดเรืองแสง emoji) Module นี้สอนให้ได้เว็บที่ดูเป็นงานออกแบบจริงและขึ้นออนไลน์ได้ภายในชั่วโมง

1. เริ่มจาก design: Figma MCP ดึง frame มาเป็นโค้ด หรือใช้ `frontend-design` กำหนดทิศทางภาพก่อนเขียน
2. สร้างเว็บด้วย Next.js (App Router) ให้ DeepSeek เขียนโค้ดหลัก Claude ดูโครงสร้าง
3. `unslop` — ไล่แก้หน้าตาแบบ AI: ระยะห่าง สี ไอคอน คำ ฟอนต์ ตามลำดับ
4. ตรวจใน browser จริง (หน้าจอ mobile + desktop)
5. Deploy: Vercel (งานเดโม/ภายใน) หรือ Nginx + Certbot + Cloudflare DNS บน server บริษัท (งานลูกค้าภาครัฐที่ต้อง on-prem)

Lab: [Lab 07](../labs/07-website.md)

## กติกาความปลอดภัยและข้อมูล

ข้อมูลลูกค้าใช้ได้กับ DeepSeek ของบริษัทเท่านั้น ส่งเข้า Claude หรือ Codex ได้เฉพาะโค้ดและข้อมูลที่ไม่มีข้อมูลส่วนบุคคลหรือความลับลูกค้า

- ห้ามใส่ API key, รหัสผ่าน หรือไฟล์ `.env` ใน prompt และห้าม commit ขึ้น git
- ปิดบังข้อมูลส่วนบุคคล (ชื่อ, เลขบัตร, เบอร์) ก่อนส่งเข้าโมเดลภายนอก ตาม PDPA
- Worker เปิดแบบอ่านอย่างเดียวเป็นค่าตั้งต้น อนุญาตคำสั่งเพิ่มทีละตัว ไม่เปิด Bash ทั้งหมด
- ตรวจ Skill หรือ MCP จากภายนอกด้วย `skill-inspector` ก่อนติดตั้ง
- ทุกคำตอบที่เป็นตัวเลข ชื่อ หรือข้อกฎหมาย ต้องมีโค้ด เทสต์ หรือคนยืนยันอีกชั้น
- คนที่สั่ง AI เป็นเจ้าของงาน ต้องอ่าน diff ก่อน merge ทุกครั้ง

Lab: [Lab 08](../labs/08-safety.md)

## ตารางวัน Onsite

| วัน | เวลา | หัวข้อ |
| --- | --- | --- |
| 1 | 09.00–09.15 | เปิดการอบรม เป้าหมาย และเช็กเครื่องทุกคน |
| 1 | 09.15–11.15 | Module 1: AI เบื้องต้น + DeepSeek บน B200 (รวม Lab) |
| 1 | 11.15–12.00 | กติกาความปลอดภัยและข้อมูล |
| 1 | 13.00–14.00 | Module 2: Manager-Worker และ Skill |
| 1 | 14.15–16.00 | Module 6: ทำ Product (Lab กลุ่ม) |
| 1 | 16.00–16.30 | นำเสนอผลกลุ่ม ถาม-ตอบ |
| 2 | 09.00–10.15 | Module 3: เอกสาร Dev และรายงาน |
| 2 | 10.30–11.15 | Module 4: สไลด์ (Canva, Figma) |
| 2 | 11.15–12.00 | Module 7: ทำเว็บไซต์ |
| 2 | 13.00–14.15 | Module 5: ทำคลิปวิดีโอ |
| 2 | 14.30–15.30 | แต่ละคนเลือกงานจริง 1 ชิ้น วางแผนใช้ AI ต่อ 2 สัปดาห์ |
| 2 | 15.30–16.00 | สรุป แจกคู่มือ ปิดการอบรม |

ถ้าได้ Onsite 1 วัน ใช้ตารางวันแรก แล้วสาธิต Module 3–5 แทน Lab

ติดตามหลังอบรม: สัปดาห์ละ 1 ครั้ง 30 นาที ดูงานที่แต่ละคนทำด้วย AI และเก็บ Skill ที่ทีมทำเพิ่มเข้า repo กลาง

## สิ่งที่ต้องเตรียมก่อนวัน Onsite

- [ ] ออก API key DeepSeek รายคนบน LiteLLM gateway พร้อม rate-limit
- [ ] ทดสอบ load: Dev ทั้งห้องเรียก DeepSeek พร้อมกันแล้วยังเร็วพอ
- [ ] ทดสอบ `ping.py` และ `eval_chat.py` ของ sample-project กับ gateway จริง
- [ ] ให้ Dev ทำ [Lab 00](../labs/00-setup.md) ล่วงหน้า
- [ ] เปิดสิทธิ์ Canva และ Figma connector ของบัญชีบริษัท และเตรียม brand kit NTI
- [ ] ทำ repo Skill กลางของบริษัท (fork krit-engineer-skills + report-writing + ชุดคลิป)

### คำถามที่ต้องตอบก่อนไป

- Dev ที่เข้าอบรมมีกี่คน ใช้ภาษา/เฟรมเวิร์กอะไรเป็นหลัก (.NET, Next.js, Python)
- เครื่อง B200 ที่ใช้มีกี่ใบ รันด้วย vLLM หรือ SGLang และรับผู้ใช้พร้อมกันได้กี่คน
- บริษัทจะซื้อ Subscription Claude / Codex ให้ Dev ทุกคน หรือเฉพาะหัวหน้าทีม
- วัน Onsite ได้ 1 หรือ 2 วัน และสถานที่มี Wi-Fi เข้า gateway ได้หรือไม่
