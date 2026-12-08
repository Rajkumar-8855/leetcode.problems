class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        sum=0
        product=1
        while n:
            a=n%10
            sum+=a
            product*=a
            n//=10

        return product - sum
        