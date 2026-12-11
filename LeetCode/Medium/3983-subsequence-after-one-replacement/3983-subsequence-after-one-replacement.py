class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        
        # s가 t보다 길면 문자를 바꿔도 subsequence가 될 수 없음
        if n > m:
            return False
        
        # 1. Prefix 매칭: pref[i]는 s[0..i]를 매칭할 때 t에서 도달하는 최소 인덱스
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break  # 이후 인덱스는 모두 매칭 불가(m 유지)
                
        # 문자를 0개 바꾸고도 이미 subsequence인 경우
        if pref[n - 1] < m:
            return True
            
        # 2. Suffix 매칭: suff[i]는 s[i..n-1]을 매칭할 때 t에서 시작하는 최대 인덱스
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break  # 이전 인덱스는 모두 매칭 불가(-1 유지)
                
        # 3. 각 인덱스 i를 1개 바꿀 위치로 가정하고 양쪽이 겹치지 않는지 확인
        for i in range(n):
            left_end = pref[i - 1] if i > 0 else -1
            right_start = suff[i + 1] if i + 1 < n else m
            
            # left_end와 right_start 사이에 s[i]가 들어갈 칸이 최소 1개 존재해야 함
            if left_end + 1 < right_start:
                return True
                
        return False
