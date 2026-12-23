class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """
        if sum(gas)<sum(cost):
            return -1
        ans=0
        diff=0
        for i in range(len(gas)):
            diff+=(gas[i]-cost[i])
            if diff<0:
                ans=i+1
                diff=0
        return ans