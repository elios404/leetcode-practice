class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        min_food = 0
        food_idx = [False] * len(hamsters)

        idx = 0
        while idx < len(hamsters):
            if hamsters[idx] == 'H':
                left, right = idx-1, idx+1
                # check (don't need to check right, cuz we don't fill food yet)
                if left >= 0 and food_idx[left]:
                    idx += 1
                    continue
                # fill food
                if right < len(hamsters) and hamsters[right] == '.':
                    min_food += 1
                    food_idx[right] = True
                    idx += 2
                    continue
                if left >= 0 and hamsters[left] == '.':
                    min_food += 1
                    food_idx[left] = True # actually not that nessesary
                    idx += 1
                    continue
                return -1
            idx += 1
        
        return min_food