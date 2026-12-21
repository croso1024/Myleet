"""
    題意 :
    給定二元樹的根節點 root,回傳層序遍歷(level order)的結果。
    同一層由左到右,每一層各自成為一個 list。

    LeetCode 102 · Medium
    URL : https://leetcode.com/problems/binary-tree-level-order-traversal/

    Example :
    root = [3,9,20,null,null,15,7] -> [[3],[9,20],[15,7]]
    root = [1]                     -> [[1]]
    root = []                      -> []

    Constraint :
    節點數量範圍為 [0, 2000]
    -1000 <= Node.val <= 1000

    思路 :
    標準 BFS 的題目,每一層初始化一個容器來裝結果. 
    時間複雜度為 O(N) , 空間複雜度也為O(N) , 因為 BFS 的 Queue 以層來存,最後一層在worse case下就是 N/2 

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

from collections import deque 
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        
        results = [] 
        queue = deque() 
        if root is not None : queue.append(root) 

        # 走 BFS
        while queue : 
            current_level_order = [] 
            level_size = len(queue) 
            for _ in range(level_size): 
                node : TreeNode = queue.popleft() 
                current_level_order.append(node.val) 
                if node.left is not None : queue.append(node.left) 
                if node.right is not None : queue.append(node.right) 
            
            # 把當層的暫存複製一份放進解
            results.append( current_level_order[:] )

        return results 
