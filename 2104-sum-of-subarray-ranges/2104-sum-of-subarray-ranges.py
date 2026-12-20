class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res = 0
        n = len(nums)

        for i in range(n):
            largest = float("-inf")
            smallest = float("inf")

            for j in range(i, n):
                largest = max(largest, nums[j])
                smallest = min(smallest, nums[j])
                res += largest - smallest
        
        return res