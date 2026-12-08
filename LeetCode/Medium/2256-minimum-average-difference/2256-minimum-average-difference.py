import math

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        if not nums:
            return 0

        left, right = 0, sum(nums)
        left_cnt, right_cnt = 0, len(nums)
        min_avg_diff = float('inf')
        ming_avg_diff_idx = -1

        for i in range(len(nums)):
            left += nums[i]
            left_cnt += 1
            right -= nums[i]
            right_cnt -= 1
            left_avg = math.floor(left / left_cnt)
            right_avg = 0 if right_cnt == 0 else math.floor(right / right_cnt)
            avg_diff = abs(left_avg - right_avg)
            if min_avg_diff > avg_diff:
                min_avg_diff = avg_diff
                min_avg_diff_idx = i
            
        return min_avg_diff_idx