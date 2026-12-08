class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        left, right = 0, sum(nums)
        min_avg_diff = float('inf')
        min_avg_diff_idx = -1

        for i in range(len(nums)):
            left += nums[i]
            right -= nums[i]
            left_avg = left // (i+1)
            right_avg = 0 if (len(nums)-i-1) == 0 else right // (len(nums)-i-1)
            avg_diff = abs(left_avg - right_avg)
            if min_avg_diff > avg_diff:
                min_avg_diff = avg_diff
                min_avg_diff_idx = i
            
        return min_avg_diff_idx