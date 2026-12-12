class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        firstMax = 0
        secondMax = 0

        for num in nums:
            num = abs(num)

            if num > firstMax:
                secondMax = firstMax
                firstMax = num
            elif num > secondMax:
                secondMax = num
        
        return firstMax * secondMax * (10 ** 5)