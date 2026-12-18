# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        #input preorder and postorder, output root(of rebuilt tree)
        #when a node is preorder that means we visit the parent node first
        #when a node inorder we visit the left child first
        #
        #base case if we have no values no tree to return
        # if not preorder or not inorder:
        #     return None
        
        # root = TreeNode(preorder[0])#we initialize the root of the tree will always be at preorder 0

        
        # mid = inorder.index(preorder[0])#this is the root spot on the inorder traversal
        # #we use the mid values to set the split the tree in half on the inorder and preorder tree
        # #in the preorder tree we traverse from 1-mid as the left tree as everything comes after the root
        # #in the inorder tree for hte left it's everything ot the left of the root
        # root.left = self.buildTree(preorder[1 : mid + 1], inorder[:mid])
        # #for the right tree it's everything after the mid index until the end, on the inorder tree it's every value right of the root value
        # root.right = self.buildTree(preorder[mid + 1 :], inorder[mid + 1 :])
        # #once we we have the tree we will return our answer 
        # return root

        preIdx = inIdx = 0
        def dfs(limit):
            nonlocal preIdx, inIdx
            if preIdx >= len(preorder):
                return None
            if inorder[inIdx] == limit:
                inIdx += 1
                return None

            root = TreeNode(preorder[preIdx])
            preIdx += 1
            root.left = dfs(root.val)
            root.right = dfs(limit)
            return root
        return dfs(float('inf'))
