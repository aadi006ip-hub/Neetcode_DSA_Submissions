# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        curr = root
        
        while curr:
            if not curr.left:
                ans.append(curr.val)
                curr = curr.right
            else:
                # Find the inorder predecessor
                pred = curr.left
                while pred.right and pred.right != curr:
                    pred = pred.right
                
                if not pred.right:
                    # Create thread and move left
                    pred.right = curr
                    curr = curr.left
                else:
                    # Revert thread, visit node, and move right
                    pred.right = None
                    ans.append(curr.val)
                    curr = curr.right
                    
        return ans

        # ITERATIVE SOLUTION -------
        # ans = []
        # stack = []
        # curr = root

        # while curr or stack:
        #     while curr:
        #         stack.append(curr)
        #         curr = curr.left

        #     curr = stack.pop()
        #     ans.append(curr.val)

        #     curr = curr.right

        # return ans


        # RECURSIVE SOLUTION ---------
        # ans = []
        # def dfs(node):
        #     if not node:
        #         return
        #     dfs(node.left)
        #     ans.append(node.val)
        #     dfs(node.right)
        # dfs(root)
        # return ans