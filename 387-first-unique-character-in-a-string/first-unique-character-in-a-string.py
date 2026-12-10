class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        a={}
        for i in s:
            a[i]=a.get(i,0)+1

        for i in range(len(s)):
            if a[s[i]]==1:
                return i
                break
            
        return -1
        