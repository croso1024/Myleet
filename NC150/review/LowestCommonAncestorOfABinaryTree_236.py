"""
    題意 :
    給定一棵一般二元樹的根節點 root,以及樹中兩個不同的節點 p、q。
    回傳 p 與 q 的最低共同祖先(LCA)。

    LCA 是同時把 p、q 當成後代的最低節點。節點可以是自己的後代,
    所以若 p 是 q 的祖先,答案就是 p。節點值全部唯一,p 與 q 一定都在樹上。

    LeetCode 236 · Medium
    URL : https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

    Example :
    root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1 -> 3
    root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4 -> 5
    root = [1,2],                         p = 1, q = 2 -> 1

    Constraint :
    節點數量範圍為 [2, 10^5]
    -10^9 <= Node.val <= 10^9
    所有 Node.val 都不相同
    p != q
    p 與 q 都存在於樹中

    思路 :
    已知所有節點的value都不同. 
    我的想法是先找出從 root 到 p / q 各自的路徑. 
    接著透過路徑比對來找出最低共同祖先. 這樣的話可能要走訪一次整棵樹 , 時間複雜度 O(N) , 同時存下兩條路徑 O(H) , worsecase 下 O(N) 

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        def _find_path( node : 'TreeNode' , path : list , target : int ) :
            
            if node.val == target : 
                path.append(node)
                return  path , True 
            
            # 嘗試往下展開. 
            left_find = False 
            right_find = False 
            left_path = [] 
            right_path = [] 

            if node.left is not None : 
                left_path , left_find = _find_path(node.left , path , target = target )
            
            if node.right is not None :
                right_path , right_find = _find_path(node.right , path , target = target ) 
            
            # 在左or右邊有找到目標節點 , 把路徑傳回去
            if left_find : 
                return [node] + left_path , True 
            if right_find : 
                return [node] + right_path , True 
            return [node] , False
        
        # 先找到通往 p / q 兩條路徑
        path_p , _ = _find_path( root , path = [] , target = p.val) 
        path_q , _ = _find_path( root , path = [] , target = q.val) 

        # 有了路徑之後就要來比對,並找出最小祖先. 
        # e.g. [a->b->c] [a]

        if root.val == p.val : return p 
        if root.val == q.val : return q 
        i = 1 
        # 先假設 root 是一樣的,從第一層開始
        while i < len(path_p) and i < len(path_q) : 
            
            # 如果出現分岔 ,那共同祖先就是前一個
            if path_p[i].val != path_q[i].val : 
                return path_p[i-1] 
            
            i += 1 
        
        # 如果走完了, 代表有某個節點已經結束.這時仍然指向前一個
        return path_p[i-1]
            
            
                        