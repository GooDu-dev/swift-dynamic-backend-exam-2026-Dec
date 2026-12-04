"""
เขียบนโปรแกรมหา index ของตัวเลขที่มีค่ามากที่สุดใน list

[Input]
numbers: list of numbers

[Output]
index: index of maximum number in list

[Example 1]
input = [1,2,1,3,5,6,4]
output = 5

[Example 2]
input = []
output = list can not blank
"""


class Solution:

    def find_max_index(self, numbers: list) -> int | str:
        if len(numbers) == 0:
            return "list can not blank"
        
        # จากที่ดูคือ list ไม่เรียงดังนั้นเราใช้ binary search ไม่ได้
        # ดังนั้น logic ที่เราควรไปจะเป็น sequential search ธรรมดา
        # O(n)

        max = 0
        rindex = 0
        for index, num in enumerate(numbers):
            if num > max:
                max = num
                rindex = index
        return index