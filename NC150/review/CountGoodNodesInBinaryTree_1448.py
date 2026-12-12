"""
    題意 :
    給定二元樹的根節點 root。
    若從 root 走到節點 X 的路徑上,沒有任何節點值大於 X,則 X 是 good node。
    回傳 good node 的數量。root 本身一定是 good node。

    LeetCode 1448 · Medium
    URL : https://leetcode.com/problems/count-good-nodes-in-binary-tree/

    Example :
    root = [3,1,4,3,null,1,5] -> 4
    root = [3,3,null,4,2]     -> 3
    root = [1]                -> 1

    Constraint :
    節點數量範圍為 [1, 10^5]
    -10^4 <= Node.val <= 10^4

    思路 :
    直接展開 Tree , 過程當中用global var記住 good node 的數量即可. 
    展開過程,隨時記錄目前展開枝最大的值

    複雜度 :
    時間複雜度 O(N) , 空間 O(h) , 極端情況下為 O(N)

    複習評語 : 蠻直覺的簡單題目
"""



# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        counter = 0 
        def _count(node : TreeNode , maximum : int) : 
            nonlocal counter 

            if node is None : return 

            if node.val >= maximum : counter += 1 

            _count(node.left , max(node.val, maximum))
            _count(node.right , max(node.val, maximum))

        _count(root , maximum = root.val)
        return counter 
        