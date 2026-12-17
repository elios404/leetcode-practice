class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        left_side = [[0,0] for i in range(len(nums))] #gap 0 means, can be changed depends on the other side
        left_side[1][0] = 1
        left_side[2] = [2, nums[1] - nums[0]]
        for i in range(3, len(nums)):
            if (nums[i-1] - nums[i-2]) == left_side[i-1][1]:
                left_side[i] = [left_side[i-1][0]+1, left_side[i-1][1]]
            else:
                left_side[i] = [2, nums[i-1] - nums[i-2]]
        
        right_side = [[0, 0] for i in range(len(nums))]
        right_side[-2][0] = 1
        right_side[-3] = [2, nums[-1] - nums[-2]]
        for i in range(len(nums)-4, -1, -1):
            if (nums[i+2] - nums[i+1]) == right_side[i+1][1]:
                right_side[i] = [right_side[i+1][0]+1, right_side[i+1][1]]
            else:
                right_side[i] = [2, nums[i+2] - nums[i+1]]

        max_len = 0
        for i in range(len(nums)):
            if i == 0:
                max_len = max(max_len, right_side[i][0]+1)
            elif i == len(nums)-1:
                max_len = max(max_len, left_side[i][0]+1)
            else:
                mid_value = (nums[i+1] + nums[i-1]) // 2
                mid_gap = (nums[i+1] - nums[i-1]) // 2
                if mid_value != (nums[i+1] + nums[i-1]) / 2: #can't connect left and right
                    max_len = max(max_len, max(left_side[i][0], right_side[i][0])+1)
                elif left_side[i][1] == right_side[i][1] and left_side[i][1] == mid_gap:
                    max_len = max(max_len, left_side[i][0] + right_side[i][0] + 1)
                elif left_side[i][1] == mid_gap:
                    max_len = max(max_len, max(left_side[i][0]+1, right_side[i][0])+1)
                elif right_side[i][1] == mid_gap:
                    max_len = max(max_len, max(left_side[i][0], right_side[i][0]+1)+1)
                else:
                    max_len = max(max_len, max(left_side[i][0], right_side[i][0])+1)

        return max_len