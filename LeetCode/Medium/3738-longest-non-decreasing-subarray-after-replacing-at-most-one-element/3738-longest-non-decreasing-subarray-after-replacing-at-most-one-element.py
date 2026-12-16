class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return 1

        left_side = [0] * n
        left_side[1] = 1

        for i in range(2, n):
            if nums[i-1] >= nums[i-2]:
                left_side[i] = left_side[i-1] + 1
            else:
                left_side[i] = 1

        right_side = [0] * n
        right_side[n-2] = 1

        for i in range(n-3, -1, -1):
            if nums[i+1] <= nums[i+2]:
                right_side[i] = right_side[i+1] + 1
            else:
                right_side[i] = 1

        max_len = 0

        for i in range(n):
            left_len, right_len = left_side[i], right_side[i]

            if 0 < i < n-1 and nums[i-1] <= nums[i+1]:
                curr_len = left_len + right_len + 1
            else:
                curr_len = max(left_len, right_len) + 1

            max_len = max(max_len, curr_len)

        return max_len