class Solution(object):
    def search(self, nums, t):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==t:
                return m
            if nums[m]<=nums[r]:
                if nums[m]<=t<=nums[r]:
                    l=m+1
                else:
                    r=m-1
            else:
                if nums[l]<=t<=nums[m]:
                    r=m-1
                else:
                    l=m+1
        
        return -1
        