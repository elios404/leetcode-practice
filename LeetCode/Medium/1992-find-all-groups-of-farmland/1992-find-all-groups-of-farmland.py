from collections import deque

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        def findBottomRight(i:int, j:int) -> list:
            #down, right
            di = [1, 0] 
            dj = [0, 1]
            bottomRight = [i, j]
            q = deque()
            q.append(bottomRight)
            land[i][j] = -1 # visited

            while q:
                ci, cj = q.popleft()
                bottomRight = [ci, cj]

                for d in range(2):
                    ni, nj = ci + di[d], cj + dj[d]
                    if ni < 0 or ni >= len(land) or nj < 0 or nj >= len(land[0]):
                        continue
                    if land[ni][nj] != 1:
                        continue
                    q.append([ni, nj])
                    land[ni][nj] = -1
            
            return bottomRight
        
        ans = []
        for i in range(len(land)):
            for j in range(len(land[0])):
                if land[i][j] == 1:
                    bottomRight = findBottomRight(i, j)
                    ans.append([i, j] + bottomRight)
        
        return ans