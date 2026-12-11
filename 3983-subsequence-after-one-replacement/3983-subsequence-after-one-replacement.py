class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        exact = changed = 0

        for ch in t:
            if changed < n and s[changed] == ch:
                changed += 1

            if exact < n:
                changed = max(changed, exact + 1)

                if s[exact] == ch:
                    exact += 1

            if changed == n:
                return True

        return False