class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        numToIdx = {num : idx for idx, num in enumerate(nums)}

        for pre, post in operations:
            idx = numToIdx.pop(pre)
            nums[idx] = post
            numToIdx[post] = idx

        return nums