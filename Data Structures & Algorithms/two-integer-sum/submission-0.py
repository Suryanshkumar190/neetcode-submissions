class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
         for i in range(len(nums)):                 # i = pehle toy ki jagah
            for j in range(i + 1, len(nums)):      # j = uske baad wale toy ki jagah
                if nums[i] + nums[j] == target:    # jod sahi hai?
                    return [i, j] 