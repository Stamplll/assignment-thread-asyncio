# Python Concurrency Demo (asyncio / thread / process pool)

ตัวอย่างโปรแกรมขนาดเล็กเพื่อทดลองใช้งาน:
- **asyncio** (เหมาะกับงาน I/O)
- **thread** (เหมาะกับ I/O ที่ใช้ blocking)
- **process pool** (เหมาะกับงาน CPU-bound)

## วิธีรัน
```bash
python asyncio_demo.py
python thread_demo.py
python process_pool_demo.py
```

## สรุป
- `asyncio` ทำงานแบบ asynchronous เหมาะกับงานรอ I/O หลายงาน
- `thread` ช่วยงาน I/O ที่มี blocking โดยไม่หยุดโปรแกรมหลัก
- `process pool` แยกโปรเซส เหมาะกับงานคำนวณหนัก