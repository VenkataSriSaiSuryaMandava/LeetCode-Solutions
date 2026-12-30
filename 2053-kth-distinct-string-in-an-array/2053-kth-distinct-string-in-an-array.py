class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        arrCount = defaultdict(int)

        for string in arr:
            arrCount[string] += 1

        for string in arr:
            if arrCount[string] == 1:
                k -= 1
            
            if k == 0:
                return string
        
        return ""