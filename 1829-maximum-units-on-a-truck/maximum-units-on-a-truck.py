class Solution(object):
    def maximumUnits(self, boxTypes, truck):
        """
        :type boxTypes: List[List[int]]
        :type truckSize: int
        :rtype: int
        """
        boxTypes.sort(key=lambda a:a[1],reverse=True)
        units=0

        for b,u in boxTypes:
            if truck ==0:
                break
            b_taken=min(truck,b)
            units+=(b_taken*u)
            truck-=b_taken

        return units
        