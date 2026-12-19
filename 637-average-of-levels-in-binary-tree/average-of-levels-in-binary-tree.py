# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def averageOfLevels(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[float]
        """
        if root is None:
            return []

        q=[root]
        res=[]
        count=0
        while q:
            lev=[]
            avg=0
            for i in range(len(q)):
                cur=q.pop(0)
                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
                lev.append(cur.val)
                
                avg=float(sum(lev))/len(lev)

            res.append(avg)
        return res
        