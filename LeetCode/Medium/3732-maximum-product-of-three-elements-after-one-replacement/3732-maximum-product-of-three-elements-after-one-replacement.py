class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        num1, num2 = abs(nums[0]), abs(nums[1])
        max1, max2 = max(num1, num2), min(num1, num2)

        for i in range(2, len(nums)):
            curr = abs(nums[i])
            if max1 < curr:
                max2 = max1
                max1 = curr
            elif max2 < curr:
                max2 = curr
        
        return abs(max1 * max2 * (10**5))