# 日本語 Dojo — Japanese Zero to Hero

> **[Open the English interactive course](Learn.html)**
> Download the HTML file and open it in your browser. Each of the 42 chapters has three checked steps. Progress stays in this browser when local storage is available. The original course is documented below.

เว็บเรียนภาษาญี่ปุ่นแบบ Local-first สำหรับผู้เรียนภาษาไทย เรียนได้จากศูนย์จนถึงหัวข้อขั้นสูง และติดตามความก้าวหน้าในเบราว์เซอร์ของตนเอง

## Quick start (Windows)

สิ่งที่ต้องมี: Git (สำหรับ clone), Python 3 (สำหรับเปิด local server), และ Chrome/Edge/Firefox รุ่นใหม่ ไม่ต้องติดตั้ง npm packages, Docker, database หรือ API key

หลังสร้าง repository บน GitHub และ push โปรเจกต์นี้แล้ว:

```powershell
git clone https://github.com/YOUR_USERNAME/japanese-zero-to-hero.git
cd japanese-zero-to-hero
python serve.py
```

หรือแตก ZIP แล้วดับเบิลคลิก `start.bat` หรือใช้ `py -3 serve.py` บน Windows

เปิด <http://127.0.0.1:8765/> หากเบราว์เซอร์ไม่เปิดอัตโนมัติ กด Ctrl+C เพื่อหยุดเซิร์ฟเวอร์ ใช้ URL เดิมทุกครั้งเพื่อให้มองเห็น Progress เดิม

macOS/Linux: `./start.sh` หรือ `python3 serve.py` จากโฟลเดอร์โปรเจกต์

หน้าเว็บทั้งหมดอยู่ในเครื่อง ไม่ต้องใช้อินเทอร์เน็ตสำหรับบทเรียน แบบทดสอบ และบัตรคำ ส่วนลิงก์ภายนอกและเสียงสังเคราะห์บางเสียงอาจต้องเชื่อมต่ออินเทอร์เน็ต

## หลักสูตร v1.0.0

| ระดับ | บท | เป้าหมาย |
|---|---:|---|
| Foundation | 6 | ฮิรางานะ คาตาคานะ โมระ เสียงยาว คันจิเบื้องต้น คำทักทาย |
| N5 | 6 | โครงประโยค คำช่วย กริยาสุภาพ คุณศัพท์ เวลา รูป て |
| N4 | 6 | รูปธรรมดา รูปสามารถ ประสบการณ์ การให้/รับ เงื่อนไข หน้าที่ |
| N3 | 6 | สกรรม/อกรรม Passive/Causative การอนุมาน จุดประสงค์ อ่านประกาศ |
| N2 | 6 | ไวยากรณ์ระดับกลางสูง เคโงะ วิเคราะห์บทความ ฟังคำสั่ง |
| N1 | 6 | ไวยากรณ์เชิงนามธรรม เงื่อนไขทางการ บรรณาธิการ เจตนาแฝง |
| Expert | 6 | อีเมล การประชุม รายงาน IT การเขียน การออกเสียง Capstone |

รวม 42 บท, 126 บัตรคำ, 84 ตัวอย่าง, 168 คำถาม (42 คำถามหลักและ 126 คำถามศัพท์) และแบบฝึกปฏิบัติ 42 งาน แบบทดสอบรวมระดับใช้คำถามเดิม 24 ข้อสลับลำดับ

บทเรียนแต่ละบทมีคำอธิบาย ตัวอย่างญี่ปุ่น–ไทย คำศัพท์พร้อมคำอ่าน ฝึกปฏิบัติและช่องบันทึก แบบทดสอบทีละข้อและเฉลย เกณฑ์ผ่าน 80% (Quiz 4 ข้อจึงต้องถูกทั้ง 4 ข้อ) ระบบไม่ล็อกบทถัดไป

## วิธีเรียน

- เรียนตามลำดับ Foundation → N5 → N4 → N3 → N2 → N1 → Expert
- อ่านบทเรียน ฟังเสียงและพูดตาม เขียนคำตอบแบบฝึก แล้วทำ Quiz
- ทบทวนบัตรคำที่ปลดล็อกหลังผ่าน Quiz ระบบ SRS แบบง่าย: จำได้ให้ทบทวนวันถัดไป แล้วเพิ่มเป็นสองเท่าจนถึง 90 วัน; จำไม่ได้ให้กลับมาอีก 10 นาที
- แบบฝึกเขียน/พูดเป็นการประเมินตนเอง ไม่ตรวจด้วย AI อัตโนมัติ ใช้ feedback จากผู้สอนหรือผู้ใช้ภาษาญี่ปุ่นประกอบ
- ฝึกสื่อจริงและทำข้อสอบทางการเพิ่มเติมก่อนประเมินความพร้อมสอบ JLPT

## Progress

หน้า Dashboard แสดงจำนวนบทที่ผ่าน ร้อยละรวม ระดับ และบัตรคำถึงกำหนด ระบบเก็บคะแนนสูงสุด คะแนนล่าสุด จำนวนครั้ง บันทึกงาน สถานะแบบฝึก บทล่าสุด และกำหนดบัตรคำใน `localStorage` key `nihongo-dojo-v1` ตาม browser profile และ origin `http://127.0.0.1:8765` ไม่ได้เก็บใน Git และไม่มีบัญชีผู้ใช้

ใช้เมนู **ข้อมูลการเรียน → Export JSON** เพื่อสำรองเป็นไฟล์ และ Import เมื่อต้องการย้ายเครื่องหรือเบราว์เซอร์ (จะแทนที่ข้อมูลเดิม) ควรสำรองก่อนล้าง browser data หรือเปลี่ยนเครื่อง การเปิดหลายแท็บเพื่อแก้ไขพร้อมกันไม่รองรับการ merge; ใช้แท็บเดียวเป็นหลัก แบบทดสอบรวมระดับไม่บันทึกคะแนน และ Quiz ที่ทำไม่จบไม่ถูกบันทึก

## เสียงภาษาญี่ปุ่น

ใช้ Web Speech API และเลือกเสียง `ja` ที่ระบบ/เบราว์เซอร์มีให้ หากไม่มีเสียงญี่ปุ่น ให้ติดตั้ง Japanese language/speech pack ของระบบ หรือลองเบราว์เซอร์อื่น ไม่รับประกันความพร้อมใช้งานออฟไลน์ของทุก voice และไม่ใช่เสียงบันทึกเจ้าของภาษา ไม่มี speech recognition หรือระบบให้คะแนนการพูด

## โครงสร้างโปรเจกต์

```text
japanese-zero-to-hero/
├── index.html          # HTML shell
├── style.css           # Responsive UI
├── app.js              # Dashboard, lessons, quizzes, flashcards, settings
├── logic.js            # Progress, scoring, SRS, import validation
├── course.txt          # ต้นฉบับเนื้อหาที่แก้ไขได้
├── data/course.js      # ข้อมูลบทเรียนที่ compile แล้ว
├── scripts/build_course.py
├── tests/logic.test.js
├── serve.py            # Local HTTP server, stdlib only
├── start.bat           # Windows launcher
├── start.sh            # macOS/Linux launcher
└── README.md
```

## เพิ่มเนื้อหา / พัฒนา

แก้ `course.txt` โดยเก็บรูปแบบ `# ระดับ|ชื่อ|เป้าหมาย` และแต่ละบรรทัดของบทเรียนมี 10 ช่องคั่นด้วย `|`: ชื่อ, คำอธิบาย, ตัวอย่าง 1, ตัวอย่าง 2, คำศัพท์ (คำ~คำอ่าน~ความหมาย คั่นแต่ละคำด้วย `;`), คำถาม, คำตอบ, ตัวลวงคั่นด้วย `;`, เฉลย, แบบฝึก ห้ามใช้เครื่องหมายคั่นในข้อความ ตัวอย่างใช้ ` — ` คั่นญี่ปุ่นกับไทย ห้ามสลับลำดับหรือลบบทเดิมโดยไม่วางแผน migration เพราะ ID เกิดจากระดับ+ลำดับบท

```sh
python scripts/build_course.py
node --check app.js
node tests/logic.test.js
```

Node.js ใช้เฉพาะตอนรัน test ไม่จำเป็นต่อการเรียน ปรับจำนวนบทที่คาดหวังใน test เมื่อขยายหลักสูตร

## นำขึ้น GitHub

สร้าง repo เปล่าชื่อ `japanese-zero-to-hero` ในบัญชี GitHub ของคุณ จากโฟลเดอร์ที่แตก ZIP แล้วรัน:

```sh
git init
git add .
git commit -m "Initial Japanese learning course"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/japanese-zero-to-hero.git
git push -u origin main
```

แทน `YOUR_USERNAME` ด้วยชื่อจริงของคุณ GitHub อาจขอ login/token ตามการตั้งค่า ไม่ต้องนำไฟล์ Progress ส่วนตัวขึ้น GitHub (มี `.gitignore` สำหรับไฟล์ export ชื่อมาตรฐานแล้ว)

## ขอบเขตและแหล่งอ้างอิง

เนื้อหานี้เป็นหลักสูตรเริ่มต้นฉบับย่อและโครงสำหรับขยายต่อ ไม่ใช่ข้อสอบทางการหรือหลักสูตรรับรอง JLPT ครบทุกคำศัพท์/คันจิ/ไวยากรณ์ การสอบ JLPT ไม่ได้ทดสอบการพูดและเขียนโดยตรง ระดับ Expert ในโปรเจกต์คือเส้นทางฝึกใช้งานเพิ่มเติม ไม่ใช่ระดับ JLPT อย่างเป็นทางการ

- [JLPT: official level summary](https://www.jlpt.jp/e/about/levelsummary.html)
- [JLPT: official sample questions](https://www.jlpt.jp/e/samples/sampleindex.html)
- [Japan Foundation: free learning resources, Irodori & Minato](https://www.jpf.go.jp/jft-basic/e/support/index.html)

เนื้อหาและตัวอย่างในโปรเจกต์แต่งขึ้นเพื่อการเรียน ไม่ได้คัดลอกข้อสอบทางการ
