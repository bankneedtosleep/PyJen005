# PyJen005

โปรแกรมบวกเลขอย่างง่ายด้วย Python ของรหัสนักศึกษา s6752410005  
โฟลเดอร์โปรเจกต์: `PyJen005` (เลข 3 ตัวท้ายของรหัสนักศึกษา)

## วิธีรัน

```bat
python add.py
python add.py 12 30
```

## วิธีทดสอบ

```bat
python -m unittest -v
```

## Jenkins

เมื่อ push ขึ้น GitHub แล้ว Jenkins จะทำงานอัตโนมัติ 3 ขั้นตอน

1. **Build** — คอมไพล์ `add.py` และ `test_add.py` แล้วเก็บไฟล์ไว้ใน `build/`
2. **Test** — รัน `python -m unittest -v`
3. **Deploy** — คัดลอกโปรแกรมไปที่ `C:\s6752410005\deploy\PyJen005` แล้วทดลองบวก `12 + 30`

Jenkins ตรวจ repository ทุกนาที (`Poll SCM`) ดังนั้นการ push ขึ้น branch `main` จะทำให้ pipeline เริ่มเอง
