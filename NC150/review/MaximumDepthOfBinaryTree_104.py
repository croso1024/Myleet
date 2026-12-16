"""
    題意 :
    給定二元樹的根節點 root,回傳這棵樹的最大深度。
    最大深度定義為:從 root 走到最遠葉節點,沿路上的節點總數。

    LeetCode 104 · Easy
    URL : https://leetcode.com/problems/maximum-depth-of-binary-tree/

    Example :
    root = [3,9,20,null,null,15,7] -> 3
    root = [1,null,2]              -> 2

    Constraint :
    節點數量範圍為 [0, 10^4]
    -100 <= Node.val <= 100

    思路 : 
    這一題看起來只是一個很標準的 tree 走訪. 用遞迴直接返回樹本身的深度.
    遞迴式的定義為 "返回包含給定節點在內 , 該節點與其子樹的最大深度" 
    則邊界條件為節點為 None => 回空 , 單一節點回 1 
    若該節點有左右子樹 , 則回 max( 左子樹最大深度 , 右子樹最大深度 ) + 1 

    複雜度 : 
    時間複雜度是 O(N) , 基本上就是爬進所有樹裡面的節點 , 空間則是取決於遞迴深度, Worse Case O(N) 

    複習評語 :
"""
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None : return 0 
        max_depth_of_lsubtree = self.maxDepth(root.left) 
        max_depth_of_rsubtree = self.maxDepth(root.right) 
        return 1 + max(max_depth_of_lsubtree , max_depth_of_rsubtree) 
