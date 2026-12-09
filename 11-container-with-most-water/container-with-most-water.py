class Solution(object):
    def maxArea(self, h):
        """
        :type height: List[int]
        :rtype: int
        """
        cap=0
        i=0
        j=len(h)-1
        while i<j:
            hi=min(h[i],h[j])
            width=j-i
            cap=max(cap,hi*width)
            if h[i]<h[j]:
                i+=1
            else:
                j-=1

        return cap
