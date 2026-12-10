class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        idxs = {num: idx for idx, num in enumerate(nums)}

        for old, new in operations:
            idx = idxs.pop(old) # location in list 'nums'
            idxs[new] = idx
            nums[idx] = new
        
        return nums