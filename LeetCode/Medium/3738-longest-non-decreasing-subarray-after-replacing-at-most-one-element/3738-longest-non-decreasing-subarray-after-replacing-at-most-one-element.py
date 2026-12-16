class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        left_side = [0] * len(nums)
        prev_left = -(10**9)
        for i in range(1, len(nums)):
            if nums[i-1] >= prev_left:
                left_side[i] = left_side[i-1] + 1
            else:
                left_side[i] = 1
            prev_left = nums[i-1]
        
        right_side = [0] * len(nums)
        prev_right = 10**9
        for i in range(len(nums)-2, -1, -1):
            if nums[i+1] <= prev_right:
                right_side[i] = right_side[i+1] + 1
            else:
                right_side[i] = 1
            prev_right = nums[i+1]
        
        max_len = 0
        for i in range(len(nums)):
            left_len, right_len = left_side[i], right_side[i]
            if i > 0 and i < len(nums)-1 and nums[i-1] <= nums[i+1]:
                curr_len = left_len + right_len + 1
            else:
                curr_len = max(left_len, right_len) + 1
            
            max_len = max(max_len, curr_len)
        
        return max_len
