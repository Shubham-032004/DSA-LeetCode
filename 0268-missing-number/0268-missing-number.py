class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        # total = n * (n + 1)//2
        # actual = sum(nums)
        # return total - actual
        for i in range(n +1):
            if i not in nums:
                return i
        