# ระบบ Sync ข้อมูลจาก Notion ไปยัง PostgreSQL

โปรเจกต์นี้เป็นระบบสำหรับดึงข้อมูลจาก Notion Database แล้วนำมาบันทึกลงใน PostgreSQL โดยรองรับการอัปเดตข้อมูลซ้ำ (UPSERT)

---

## 🎯 ภาพรวมการทำงานของระบบ

เมื่อรันโปรแกรม:

1. ระบบจะเชื่อมต่อกับ Notion API
2. ดึงข้อมูล Task (Task Name, Status, Due Date)
3. แปลงข้อมูลให้อยู่ในรูปแบบที่เหมาะกับ PostgreSQL
4. บันทึกข้อมูลลงฐานข้อมูล
5. หากข้อมูลเดิมมีอยู่แล้ว จะทำการอัปเดตแทนการสร้างซ้ำ

---

## 🛠 สิ่งที่ต้องเตรียมก่อนใช้งาน

- Python 3.9 ขึ้นไป
- PostgreSQL 14 ขึ้นไป
- Notion Integration Token
- pip

---

## ⚙️ ขั้นตอนการติดตั้ง

### 1) Clone โปรเจกต์

```bash
git clone <repository-url>
cd notion-postgres-sync

### 2) ติดตั้ง Dependencies
pip install -r requirements.txt

### 3) สร้างไฟล์ .env
NOTION_TOKEN=your_notion_token
DATABASE_ID=your_database_id
DB_HOST=localhost
DB_NAME=notion_sync
DB_USER=your_username
DB_PASSWORD=
DB_PORT=5432

----

การตั้งค่า PostgreSQL

สร้าง Database:
CREATE DATABASE notion_sync;
สร้าง Table:
CREATE TABLE tasks (
    notion_id TEXT PRIMARY KEY,
    task_name TEXT,
    status TEXT,
    due_date TIMESTAMP
);

วิธีการรันโปรแกรม
python main.py