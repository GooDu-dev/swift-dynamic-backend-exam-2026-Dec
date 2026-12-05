## Question
![](/assets/q_idempotency.png)
## Response Section

Idempotency คือหลักการที่บอกว่าหากผู้ใช้ submit request มาสองครั้งเราจะถือว่าเป็นการทำงานครั้งเดียว ซึ่งตัวอย่างคือการโอนเงิน ในกรณีที่แอปช้าผู้ใช้อาจจะกดโอนเงินมาสองครั้งซึึึ่งจะทำเกิดการหักเงินสองครั้งทั้ง ๆ ที่ความเป็นจริงอาจจะต้องการหักเงินแค่ครั้งเดียว

หรือกรณีที่ผมทำ microservice แล้วส่ง webhook ให้ผู้ใช้ ตัว Google Cloud Tasks ถูกตั้งให้มี retry + backOff ซึ่งจะทำให้สามารถเกิดกรณีที่ข้่อมูลเดียวกันส่งไปหาผู้ใช้สองครั้ง ในการออกแบบ API เพื่อนำไปเสนอทีม Tech ของลูกค้าผมและ Tech Lead รวมถึง Seniors ได้ร่วมกันออกแบบ ID ที่จะส่งไปให้ลูกค้าผ่านทาง Response Payload เพื่อให้ลูกค้าสามารถพัฒนาระบบ Idempotency ที่เกิดจาก Session ID ของ Microservice ผมได้ รวมถึงระบบผมจะรองรับการใส่ Request ID ของลูกค้าเองและส่งกลับไปเพื่อให้ลูกค้าสามารถทำ Idempotency จาก ID ของลูกค้าเองได้เช่นกัน

จากที่ผมได้พัฒนาระบบแบ่งไอเดียการพัฒนา Idempotency ของผมเป็นสองแบบ
1. Idempotency ผ่าน ID ตรง ๆ เลย
การพัฒนารูปแบบนี้คือการสร้าง ID มาสำหรับ workflow นั้น ๆ เช่น workflow_id ซึ่งจะมีค่าคงที่ต่อ workflow ต่อให้ request มีการ retry เราก็จะส่ง workflow_id เหมือนเดิมไป

```python

@app.post("/foo")
def create_foo(self, request, body):
    workflow_id = uuid.uuid7()

    response = request.post(
        THIRD_PARTY_HOST, 
        body, 
        headers={
            "Content-Type": "application/json",
            "Request-X-ID": workflow_id
        }
    )

    ...

    return HTTPResponse(201, {
        "message": "job is created successfully",
        "timestamp": datetime.now(),
        "workflow_id": workflow_id,
        ...
    })

@app.post("/foo/webhook")
def webhook_foo(self, request. body):
    req_header = request.header
    workflow_id = self.get_workflow_id(body)
    if workflow_id != req_header['Request-X-ID']:
        # อันนี้อยู่ที่ออกแบบ แต่ผมมีการใช้ key ที่ส่งไปเป็น guard ด้วย โดยทำการ encrypt เอาไว้ก็จะมีการเช็คว่า key ตรงกับที่มีในฐานข้อมูลไหม
        return HTTPResponse(403, ...)

    ...

@app.get("/foo")
def get_foo(self, request, params):
    workflow_id = params.workflow_id
    workflow = self.get_worfklow(workflow_id)
    ...

```

2. Idempotency จาก architecture
โดยผมมีการสร้าง microservice แบบ asynchronous ขึ้นมาซึ่งจะใช้เวลา 1-2 วันถึงจะได้ข้อมูล​ และในระหว่าง 1-2 วันนั้น มีโอกาสที่จะมี request ข้อมูลซ้ำเข้ามา ผมไม่อยากให้เกิด request ไปหา third party ซ้ำ แต่ลูกค้าก็จะยังต้องได้ webhook response กลับไปเมื่อมีข้อมูลอยู่ดี

ดังนั้นสิ่งที่ผมทำคือการสร้าง 2 layers ของ request เรียกว่า transaction และ job
- transaction คือ inbound request จากลูกค้า
- job คือ outbound request ไปหา third party

ความสัมพันธ์คือ transaction <-M- -1-> Job ซึ่งจะทำให้ต่อให้เราได้รับข้อมูล request เดิมมาเป็นสิบเป็นร้อยครั้ง มันจำเช็คตามลำดับนี้เสมอ
1. ร้องขอข้อมูลแล้วมี cache
    - ส่งข้อมูลกลับทันที
2. ร้องขอข้อมูลแล้วไม่มี cache และยังไม่มี job
    - สร้าง job
    - สร้าง transaction ให้โยงไปหา job
    - ส่ง response กลับไปหาลูกค้าว่าสรา้ง job แล้ว รอข้อมูล
3. ร้องขอข้อมูลแล้วไม่มี cache และมี job
    - สร้าง transaction ให้โยงไปหา job ที่เปิดอยู่
    - ส่ง response กลับไปหาลูกค้าว่าสรา้ง job แล้ว รอข้อมูล

เมื่อได้รับข้อมูลก็จะ fan out ข้อมูลไปหาทุก transaction ที่โยง job นี้ไว้ แล้วจบ workflow 1 ครั้ง
โค้ดของตัวนี้จะคล้ายกับด้านบนเพราะนี่เป็น Idempotency เดียวที่ผมเคยพัฒนา ที่เหลือจะเป็นการออกแบบ ID ให้ลูกค้าเพื่อให้ลูกค้าทำ Idempotency จาก ID ของผม