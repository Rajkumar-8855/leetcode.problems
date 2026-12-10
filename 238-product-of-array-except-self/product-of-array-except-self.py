class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        p=1
        s=1
        res=[1]*len(nums)
        for i in range(0,len(nums)):
            res[i]=p
            p*=nums[i]

        for i in range(len(nums)-1,-1,-1):
            res[i]*=s
            s*=nums[i]

        return res
        