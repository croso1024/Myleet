"""
    題意 :
    給定二元樹的根節點 root,回傳這棵樹的直徑(diameter)。

    直徑是任意兩節點之間的最長路徑長度,以邊上的數量計算。
    這條路徑可以經過 root,也可以完全落在某一側子樹。

    LeetCode 543 · Easy
    URL : https://leetcode.com/problems/diameter-of-binary-tree/

    Example :
    root = [1,2,3,4,5] -> 3
    root = [1,2]       -> 1

    Constraint :
    節點數量範圍為 [1, 10^4]
    -100 <= Node.val <= 100

    思路 :

    Trivial , Post order 過程中比較左右子樹的最深深度, 相加就是"該節點為轉折的情況下",最長路徑,
    即使單鏈樹也照上述定義. 
    每一次 PostOrder迭代做一次這個判定 , 然後把當前較深的子樹+1傳上去結束

    細節上要看好題目要求 , 只有單一節點的時候也會是 0 

    

    時間複雜度為 O(N) , 空間為遞迴深度,為樹高,給定 Tree 是 Binary Tree Worse Case 也為 O(N)

"""
from typing import Optional
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        longest_path = 0 
        def _recursive(node: Optional[TreeNode])->int:
            nonlocal longest_path 
            if node is None : return 0 
            left_path = _recursive(node.left)
            right_path = _recursive(node.right) 
            longest_path = max(longest_path , left_path + right_path ) 
            return 1 + max(left_path , right_path) 
        _recursive(root) 
        return longest_path



        


