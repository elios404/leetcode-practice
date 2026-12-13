class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(s, i, c, x):
            curr_num = ord(c) - ord('a')
            next_num =  (curr_num + int(x)) % 26
            s[i] = chr(next_num + ord('a'))
        
        sList = list(s)
        for i in range(1, len(s), 2):
            shift(sList, i, sList[i-1], sList[i])
        
        return "".join(sList)