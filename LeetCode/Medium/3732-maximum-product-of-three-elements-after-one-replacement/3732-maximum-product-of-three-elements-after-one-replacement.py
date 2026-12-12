class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1, max2 = 0, 0

        for num in nums:
            curr = abs(num)

            if curr > max1:
                max2 = max1
                max1 = curr
            elif curr > max2:
                max2 = curr

        return max1 * max2 * 10**5