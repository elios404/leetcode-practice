class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        def findBottomRight(i:int, j:int) -> list:
            while i + 1 < len(land) and land[i+1][j] == 1:
                i += 1
            while j + 1 < len(land[0]) and land[i][j+1] == 1:
                j += 1
            return [i, j]

        
        ans = []
        for i in range(len(land)):
            for j in range(len(land[0])):
                if land[i][j] == 1:
                    if i - 1 >= 0 and land[i-1][j] != 0:
                        continue
                    if j - 1 >= 0 and land[i][j-1] != 0:
                        continue
                    bottomRight = findBottomRight(i, j)
                    ans.append([i, j] + bottomRight)
        
        return ans