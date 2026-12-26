"""
    題意 :
    給定二元樹的根節點 root,回傳任意非空路徑的最大路徑和。

    路徑是一串相鄰節點,每個節點最多出現一次,不必經過 root。
    路徑和是路徑上所有節點值的總和。節點值可以是負的。

    LeetCode 124 · Hard
    URL : https://leetcode.com/problems/binary-tree-maximum-path-sum/

    Example :
    root = [1,2,3]                    -> 6
    root = [-10,9,20,null,null,15,7]  -> 42

    Constraint :
    節點數量範圍為 [1, 3 * 10^4]
    -1000 <= Node.val <= 1000

    思路 :

    想法上 , 假設某個節點是轉折 ,
    那最大值會是 : 
    該節點值 + 左子樹不轉折的情況下的最大值 + 右子樹不轉折的情況下的最大值

    那要做的應該是 Bottom Up 的從葉往上.
    每一層先做 "假設自己是轉折點" 計算最大值,然後再把自己包含底下子樹不轉折情況下的最大值回傳上去.
    這樣走完全部之後 , 真正可以作為轉折點 (或著不做轉折點) 的值就會更新到全域最佳解

    時間複雜度 O(N), 為節點數,空間複雜度則為遞迴深度

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

from turtle import left


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        
        maximum_sum = float("-inf")

        
        # 每一次遞回,要把左右子樹不轉折最大路徑加上自身節點 , 來比較一次全域最大值. 
        # 然後再返回不轉折情況下經過此節點的最大路徑和
        def _recursive( node : TreeNode ) -> int: 
            nonlocal maximum_sum 
            if node is None : return 0 
            left_maximum_path = _recursive(node.left)
            right_maximum_path = _recursive(node.right) 
            
            # 更新一下以 node.val 為轉折的情況下的最大值
            maximum_sum = max(
                maximum_sum,
                node.val , 
                node.val + left_maximum_path ,
                node.val + right_maximum_path ,
                node.val + left_maximum_path + right_maximum_path
            )
            # 接著回傳 , 不轉折的情況下經過此節點的最大值
            return max(
                node.val , 
                node.val + left_maximum_path ,
                node.val + right_maximum_path 
            )
        
        _recursive(root)
    
        return maximum_sum


            