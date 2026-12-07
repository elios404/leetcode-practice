class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        min_food = 0
        last_food_idx = -1

        idx = 0
        while idx < len(hamsters):
            if hamsters[idx] == 'H':
                left, right = idx-1, idx+1
                # check (don't need to check right, cuz we don't fill food yet)
                if left >= 0 and last_food_idx == left:
                    idx += 1
                    continue
                # fill food
                if right < len(hamsters) and hamsters[right] == '.':
                    min_food += 1
                    last_food_idx = idx + 1
                    idx += 2
                    continue
                if left >= 0 and hamsters[left] == '.':
                    min_food += 1
                    idx += 1
                    continue
                return -1
            idx += 1
        
        return min_food