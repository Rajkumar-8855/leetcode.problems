class Solution(object):
    def minDepth(self, root):

        if root is None:
            return 0

        q = [root]
        depth = 1

        while q:
            for i in range(len(q)):
                cur = q.pop(0)

                if cur.left is None and cur.right is None:
                    return depth

                if cur.left:
                    q.append(cur.left)

                if cur.right:
                    q.append(cur.right)

            depth += 1

        return depth