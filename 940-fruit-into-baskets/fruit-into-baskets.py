class Solution(object):
    def totalFruit(self, f):
        """
        :type fruits: List[int]
        :rtype: int
        """
        l,total,res=0,0,0
        b={}
        for r in range(len(f)):
            b[f[r]]=b.get(f[r],0)+1
            
            while len(b)>2:
                b[f[l]]-=1
                

                if b[f[l]]==0:
                    b.pop(f[l])

                l+=1
            
            res=max(res,r-l+1)
        return res

        