"""
เขียบนโปรแกรมหาจำนวนเลข 0 ที่ออยู่ติดกันหลังสุดของค่า factorial โดยห้ามใช้ function from math

[Input]
number: as an integer

[Output]
count: count of tailing zero as an integer

[Example 1]
input = 7
output = 1

[Example 2]
input = -10
output = number can not be negative
"""


class Solution:

    def find_tailing_zeroes(self, number: int) -> int | str:
        # ยอมรับว่าอ่านโจทย์ไม่เข้าใจและตัวอย่างไม่สื่อถึงสิ่งที่ต้องการ
        # ผมเลยเอาไปค้นหาในเน็ตว่า tailing zero คืออะไรเลยไปเจอสมการคณิตศาสตร์เกี่ยวกับ
        # Sum of |n/5| + |n/25| + |n/125| + ... 
        # อ่านไปอ่านมาเหมือนผมได้เฉลยเลยเพราะมันครงตัวคณิตศาสตร์ครับ
        # ถ้าไม่อนุญาติให้หาข้อมูลสามารถหักคะแนนได้เลยเพราะผมอ่านโจทย์ไม่เข้าใจเองและไม่น่าจะทำถูกตั้งแต่แรกครับ

        if n < 0:
            return "number can not be negative"

        power = 5
        term = n // 5
        number_of_5 = term

        while term > 0:
            power *= 5
            term = n // power
            number_of_5 += term
        
        return number_of_5

