class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        res = 0
        cur = 0

        for i, ch in enumerate(s):
            cur += i - last.get(ch, -1)
            res += cur
            last[ch] = i
        
        return res