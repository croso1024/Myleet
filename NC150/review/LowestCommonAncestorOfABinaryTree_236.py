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

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
