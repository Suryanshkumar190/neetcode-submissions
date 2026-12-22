from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()              # khaali toy box

        for num in nums:          # ek-ek toy uthao
            if num in seen:       # yeh toy box mein pehle se hai?
                return True       # haan! duplicate mil gaya
            else:
                seen.add(num)
                   # nahi, toh box mein daal do

        return False              # saare toys dekh liye, koi same nahi


# ---- apne laptop pe run karne ke liye ----
s = Solution()
print(s.hasDuplicate([1, 2, 3, 3]))   # True
print(s.hasDuplicate([1, 2, 3, 4]))   # False