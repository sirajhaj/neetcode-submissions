# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        nums = []
        def inorder(root):
            if not root :
                return 
            if root.left :
                inorder(root.left)
            nums.append(root.val)
            if root.right :
                inorder(root.right)
        
        inorder(root)
        i,j = 0,len(nums)-1
        while i < j :
            if nums[i] + nums[j] == k :
                return True
            elif nums[i] + nums[j] < k :
                i+=1
            else :
                j-=1
        
        return False 
        
