# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        #if the subroot is NULL then it will be true in all instances as any none NULL tree will have null children 
        if not subRoot:
            return True
        #if the root is null and the rubroot is nonenull then it will be false as a tree cannot fit inside of NULL
        if not root:
            return False
        #if it's a subtree then we return true (if the root of the subtree is the same as the root of the tree)
        if self.sameTree(root, subRoot):
            return True
        #otherwise we must traverse the left and right children of the main tree till we find the subroot, if it is never found it will return false, if it is found it trun the same tree helper function to determine if the subroot mathces the main tree
        return (self.isSubtree(root.left, subRoot) or
               self.isSubtree(root.right, subRoot))

    def sameTree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool: #helper function to match if they are the same tree
        if not root and not subRoot:
            return True
        if root and subRoot and root.val == subRoot.val:
            return (self.sameTree(root.left, subRoot.left) and
                   self.sameTree(root.right, subRoot.right))
        return False