## Question
![](/assets/q_indexing.png)
## Response Section
ข้อดีของการทำ Database Indexing คือ
1. การ Query แบบ Binary Tree ซึ่งทำให้การค้นหาข้อมูลเปลี่ยนจาก O(n) กลายเป็น O(logN) ซึ่งช่วยปรับปรุงความเร็วการพัฒนานาขึ้นมาก ๆ
2. การทำ Index เราสามารถเลือกทำแค่บาง Column หรือเป็น Combination of columns ได้ ซึ่งจะช่วยทำให้เราสามารถปรับปรุง SQL DDL query ให้สามารถทำงานได้เร็วมากขึ้นแบบเฉพาะเจาะจงได้

แต่ข้อจำกัดการทำ Index เลยคือมันเป็น DML query ซึ่ง
1. จำเป็นต้อง lock ทั้ง table เพื่อทำงาน แม้ว่าในปี 2026 PostgreSQL จะมีการพัฒนาสร้าง index แบบไม่ lock table (CREATE CONCURRENT INDEX) ซึ่งจะใช้เวลามากกว่าเดิมแต่แลกกับการที่ยังอ่านได้อยู่
2. การสร้าง Index จะเพิ่มการใช้พื้่นที่เก็บ Index เอาไว้ด้วย

ตัวอย่างการทำ Index ที่ผมเคยทำคือการ migrate PK จาก id เก่าไป id ใหม่​ ซึ่งจำเป็นที่จะต้องสร้าง index ที่ ID ใหม่ด้วย

ผมไปค้นคว้าว่าสำหรับข้อมูลระดับหลายร้อยล้าน records ถ้าสร้าง Index เลยจะทำให้เกิด downtime 2x นาทีขึ้นไป แต่ถ้าใช้ concurrent index จะช่วยให้สามารถสร้าง index แบบที่ไม่มี downtime ได้เลย อาจจะมี lock records ที่กำลังสร้างแต่ก็ดีกว่าเกิด table locking