class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        l=0
        a=set()
        for r in range(len(nums)):
            if nums[r]  in a:
                return True
            a.add(nums[r])
            if r-l>=k:
                a.remove(nums[l])
                l+=1
        return False


    
