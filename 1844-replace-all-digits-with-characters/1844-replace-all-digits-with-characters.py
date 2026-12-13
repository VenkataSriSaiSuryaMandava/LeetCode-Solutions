class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        i = 1

        while i < len(s):
            res.append(s[i - 1])

            nextChar = chr(ord(s[i - 1]) + int(s[i]))
            res.append(nextChar)

            i += 2
        
        if i == len(s):
            res.append(s[-1])
        
        return "".join(res)