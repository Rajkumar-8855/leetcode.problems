# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def zigzagLevelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if root is None:
            return []

        q=[root]
        res=[]
        reverse=False
        count=0
        while q:
            lev=[]
            for i in range(len(q)):
                cur=q.pop(0)
                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
                
                lev.append(cur.val)
            if count%2==1:
                lev.reverse()  
            count+=1
            res.append(lev)
        return res


        