# 심플하게 하면 할 수는 있겠는데, 시간 복잡도가 커질듯?
# s:s1, sub:s2, mapping:m 

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        if len(s) < len(sub):
            return False

        # O(s2): 5000
        sub_dict = {c:[c] for c in sub}

        # O(m * s2): 1000 = 1000
        for old, new in mappings:
            if old in sub_dict and new not in sub_dict[old]:
                sub_dict[old].append(new)
        
        i, sub_idx = 0, 0
        # O(s1 * s2): 5000 * 5000 = 25,000,000
        while i < len(s):
            if sub_idx == len(sub):
                break
            c, sub_c = s[i], sub[sub_idx]
            if c in sub_dict[sub_c]:
                sub_idx += 1
                i += 1
            else:
                i -= (sub_idx - 1)
                sub_idx = 0
                
        return sub_idx == len(sub)