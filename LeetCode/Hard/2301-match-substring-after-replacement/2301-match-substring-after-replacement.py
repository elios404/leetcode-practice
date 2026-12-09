# change 1 : list to set data structure
# s:n, sub:m, mapping:k

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        if len(s) < len(sub):
            return False

        # O(m): 5000
        sub_dict = {c:{c} for c in sub}

        # O(k): 1000
        for old, new in mappings:
            if old in sub_dict and new not in sub_dict[old]:
                sub_dict[old].add(new)
        
        # O((n-m+1) * m)
        sub_idx = 0
        for i in range((len(s)-len(sub)+1)):
            for j in range(len(sub)):
                if s[i+j] not in sub_dict[sub[j]]:
                    break
                sub_idx += 1
            if sub_idx == len(sub):
                return True
            sub_idx = 0
                
        return False