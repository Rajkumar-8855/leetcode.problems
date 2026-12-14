class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        _f=-1
        _l=-1
        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
                _f=m
                r=m-1
            elif nums[m]<target:
                l=m+1
            else:
                r=m-1

        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
                _l=m
                l=m+1
            elif nums[m]<target:
                l=m+1
            else:
                r=m-1
        
        return [_f,_l]

        
        
       
        