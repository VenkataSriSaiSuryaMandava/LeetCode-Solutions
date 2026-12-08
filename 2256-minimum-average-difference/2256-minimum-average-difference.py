class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = []
        pre = 0

        for num in nums:
            prefix.append(pre)
            pre += num
        
        prefix.append(pre)
        
        res = 0
        diff = float("inf")

        for i in range(n):
            first = prefix[i + 1] // (i + 1)
            last = (prefix[n] - prefix[i + 1]) // (n - i - 1) if i < n - 1 else 0
            avgDiff = abs(first - last)

            if avgDiff < diff:
                diff = avgDiff
                res = i
        
        return res