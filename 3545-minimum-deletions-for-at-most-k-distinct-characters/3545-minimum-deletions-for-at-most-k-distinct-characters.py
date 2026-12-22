class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        d = len(counts) - k

        return sum(counts[:max(0, d)])