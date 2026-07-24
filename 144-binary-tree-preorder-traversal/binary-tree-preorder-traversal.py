# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        st = [root]
        print(st)
        l = []
        while st:
            l.append(st[-1].val)
            store = st.pop()
            if store.right: st.append(store.right)
            if store.left: st.append(store.left)
            
            #print(st)
        return l