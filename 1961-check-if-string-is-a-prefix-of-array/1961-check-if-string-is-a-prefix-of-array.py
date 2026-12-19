class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)

        for word in words:
            for char in word:
                if i == n or s[i] != char:
                    return False
                
                i += 1
            
            if i == n:
                return True
        
        return False