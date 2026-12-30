class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        arrCount = defaultdict(int)

        for string in arr:
            arrCount[string] += 1
        
        i = 0

        for string in arr:
            if arrCount[string] == 1:
                i += 1
            
            if i == k:
                return string
        
        return ""