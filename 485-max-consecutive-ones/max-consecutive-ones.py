class Solution:
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        maximum = 0

        for num in nums:
            if num == 1:
                count += 1
            else:
                maximum = max(maximum, count)
                count = 0

        return max(maximum, count)