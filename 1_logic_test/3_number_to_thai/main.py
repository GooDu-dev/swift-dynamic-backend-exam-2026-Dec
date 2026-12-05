"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_thai(self, number: int) -> str:
        # fast return ทำให้ไม่เสียเวลาคำนวน
        if number < 0:
            return "number can not less than 0"

        if number == 0:
            return "ศูนย์"

        # สร้าง ตัวแปรสำหรับการคำนวน
        # สาเหตุที่ใช้ queue แล้ว pop เพราะผมไม่มั่นใจการเขียนแบบ
        # s = digit + s
        # ว่ามันจะทำการจอง mem ติดกันใหม่ทั้งก้อนเพื่อเก็บก่อนลบทิ่งไหม ซึ่งจะทำให้ mem มัน spike ได้
        # แต่การเก็บแบบ queue มันจะค่อยเพิ่ม mem ตามที่เราเก็บทำให้ os เก็บแยกกันได้
        # ไิอเดียคิอ
        # ["หนึ่งล้านสองแสน"] => 32 Bytes ที่ต้องต่อกันในเม็ม (เลขสมมุติ)
        # ["หนึ่ง", "x", "ล้าน", "y", "w", "สอง", "แสน"] => 32 Bytes เท่ากันแต่ไม่ต้องต่อกันเก็บเป็น ptr แทนไม่ต้อง allocate mem ที่ติดกันป้องกันการจองเกินใน heap memory ได้
        queue = []
        current_digit = 0
        thai_number = { # ใช้ dict ที่มี key เป็น str เพราะเราคำนวนด้วย str ถ้าใช้ array ที่ overhead น้อยกว่าจะต้อง cast type ใหม่ทุกครั้ง
            "0": "", 
            "1": "หนึ่ง",
            "2": "สอง",
            "3": "สาม",
            "4": "สี่",
            "5": "ห้า",
            "6": "หก",
            "7": "เจ็ด",
            "8": "แปด",
            "9": "เก้า"
        }
        thai_digit = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน", "ล้าน"]
        # สร้างมาเพื่อประมวลผลผ่านข้อความ และเราจะไม่แกัไขข้อมูลจาก parameter โดยตรงกันคนมาพัฒนาต่อจะงงได้
        s_number = str(number)

        # ใช้ range เพื่อ traverse แบบ right -> left
        for i in range(len(s_number) -1, -1, -1):
            n = s_number[i]

            # เช็คว่าเป็นหน่วยล้านไหม ถ้าล้านก็เพิ่มเลย กันกรณี สิบเอ็ดล้าน
            if current_digit == 6:
                digit = thai_digit[6]
                queue.append(thai_digit[6])
                current_digit -= 6
            # ถ้าเป็นเลข 0 ไม่ใส่หน่วย
            elif n != "0":
                digit = thai_digit[current_digit]
                queue.append(digit)

            # ถ้าเป็นเลข 1 ในหลักสิบภาษาไทยอ่าน สิบ เลย ไม่ใส่เลข
            if current_digit == 1 and (n == "1"):
                pass
            # ถ้าเป็นเลข 1 ที่อยู่หัว หรืออยู่ท้ายแต่ขนาดข้อความากกว่าหลักหน่วยเลขหนึ่งกลายเป็น เอ็ด
            elif current_digit == 0 and n == "1" and len(s_number) > 1 and i != 0:
                queue.append("เอ็ด")
            # หลักสิบเลข 2 จะอ่านว่า ยี่
            elif current_digit == 1 and n == "2":
                queue.append("ยี่")
            # อ่านตามปกติ
            else:
                queue.append(thai_number[n])

            # เพิ่มหลัก
            current_digit += 1

        # อ่าน queue ทีละตัว
        rt = ""
        for _ in range(len(queue)):
            rt += queue.pop()

        return rt

if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        [101, "หนึ่งร้อยเอ็ด"],
        [-1, "number can not less than 0"],
        [0, "ศูนย์"],
        [1, "หนึ่ง"],
        [2, "สอง"],
        [3, "สาม"],
        [10, "สิบ"],
        [11, "สิบเอ็ด"],
        [12, "สิบสอง"],
        [20, "ยี่สิบ"],
        [21, "ยี่สิบเอ็ด"],
        [22, "ยี่สิบสอง"],
        [30, "สามสิบ"],
        [31, "สามสิบเอ็ด"],
        [32, "สามสิบสอง"],
        [10_000_000, "สิบล้าน"],
        [11_000_000, "สิบเอ็ดล้าน"],
        [12_000_000, "สิบสองล้าน"],
        [20_000_000, "ยี่สิบล้าน"],
        [21_000_000, "ยี่สิบเอ็ดล้าน"],
        [22_000_000, "ยี่สิบสองล้าน"],
        [30_000_000, "สามสิบล้าน"],
        [31_000_000, "สามสิบเอ็ดล้าน"],
        [32_000_000, "สามสิบสองล้าน"],
        [1_234, "หนึ่งพันสองร้อยสามสิบสี่"],
        [12_345, "หนึ่งหมื่นสองพันสามร้อยสี่สิบห้า"],
        [12_334_567, "สิบสองล้านสามแสนสามหมื่นสี่พันห้าร้อยหกสิบเจ็ด"],
        [1_191_238_070_245_892_375, "หนึ่งล้านหนึ่งแสนเก้าหมื่นหนึ่งพันสองร้อยสามสิบแปดล้านเจ็ดหมื่นสองร้อยสี่สิบห้าล้านแปดแสนเก้าหมื่นสองพันสามร้อยเจ็ดสิบห้า"],
        [1_234_567, "หนึ่งล้านสองแสนสามหมื่นสี่พันห้าร้อยหกสิบเจ็ด"]    
    ]
    for index, tc in enumerate(test_cases):
        print("Test Case: #", index + 1)
        print("Input: ", tc[0])
        # print("- stdout start -")
        result = solution.number_to_thai(tc[0])        
        # print("- stdout end -")
        print("Output: ", result)
        if result == tc[1]:
            print("Pass!")
        else:
            import os
            print("Failed")
            os.exit(0)
        print("=====")
    