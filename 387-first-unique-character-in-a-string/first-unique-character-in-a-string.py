class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        # a={}
        # for i in s:
        #     a[i]=a.get(i,0)+1

        # for i in range(len(s)):
        #     if a[s[i]]==1:
        #         return i
        #         break
            
        # return -1
        
        li=set(list(s))
        si=float('inf')
        c=0
        for i in li:
            if s.count(i)==1:
                c+=1
                si=min(si,s.index(i))
        if c==0:
            return -1
        return si
