class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        p=0
        i=0
        j=i+1
        while j<len(prices):
            if prices[i]<prices[j]:
                p=max(p,prices[j]-prices[i])
                j+=1
            else:
                i=j
                j+=1
        
        return p
        