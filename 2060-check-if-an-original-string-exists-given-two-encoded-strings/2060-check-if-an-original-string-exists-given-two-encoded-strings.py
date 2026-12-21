from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == m and j == n:
                return diff == 0

            if i < m and s1[i].isdigit():
                num = 0
                for k in range(i, m):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True

            if j < n and s2[j].isdigit():
                num = 0
                for k in range(j, n):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True

            if diff > 0:
                if j < n and s2[j].isalpha():
                    if dfs(i, j + 1, diff - 1):
                        return True

            elif diff < 0:
                if i < m and s1[i].isalpha():
                    if dfs(i + 1, j, diff + 1):
                        return True

            else:
                if i < m and j < n:
                    if s1[i].isalpha() and s1[i] == s2[j]:
                        if dfs(i + 1, j + 1, 0):
                            return True

            return False

        return dfs(0, 0, 0)