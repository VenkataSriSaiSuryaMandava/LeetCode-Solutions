class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {(a, b) for a, b in mappings}
        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and (sub[j], s[i + j]) not in allowed:
                    break
            else:
                return True

        return False