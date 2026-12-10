class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        idxs = {num: idx for idx, num in enumerate(nums)}

        for old, new in operations:
            if old in idxs and new not in idxs:
                idx = idxs[old] # location in list 'nums'
                idxs.pop(old)
                idxs[new] = idx
                nums[idx] = new
        
        return nums