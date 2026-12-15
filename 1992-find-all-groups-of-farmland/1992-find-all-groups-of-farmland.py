class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        result = []

        for r in range(m):
            for c in range(n):

                if land[r][c] == 0:
                    continue

                if r > 0 and land[r - 1][c] == 1:
                    continue

                if c > 0 and land[r][c - 1] == 1:
                    continue

                r2, c2 = r, c

                while r2 + 1 < m and land[r2 + 1][c] == 1:
                    r2 += 1

                while c2 + 1 < n and land[r][c2 + 1] == 1:
                    c2 += 1

                result.append([r, c, r2, c2])

        return result
