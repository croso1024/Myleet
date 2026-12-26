"""
    題意 :
    給定一個包含 n 個節點的無向圖(節點編號 0 到 n - 1),以及邊列表 edges,
    其中 edges[i] = [ai, bi] 表示節點 ai 與 bi 之間有一條無向邊。

    回傳這張圖中連通分量(connected components)的總數。

    LeetCode 323 · Medium
    URL : https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/

    Example :
    n = 5, edges = [[0,1],[1,2],[3,4]]       -> 2
    n = 5, edges = [[0,1],[1,2],[2,3],[3,4]] -> 1

    Constraint :
    1 <= n <= 2000
    1 <= edges.length <= 5000
    edges[i].length == 2
    0 <= ai <= bi < n
    ai != bi
    沒有重複的邊

    思路 :
    Given n 節點 , 以及一排 Edge , 這一題明顯就是實作 Union Find 併查集就能搞定.
    每一次合併與確認連接 ,都會對樹高做一次整理. 


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""


class UnionFind : 

    def __init__(self, size : int ) : 
        self.size = size 
        # 初始化的時候每一個節點的根都是自己
        self.union_root = [i for i in range(size)] 
        self.union_tree_weight = [1 for _ in range(size)]  
        # 紀錄連通分量總數
        self.count = size  

    # 尋找一個節點的根 , 順便做樹的正規化 , 消耗樹高的時間複雜度加上空間.但會壓平樹
    def find(self, node : int): 
        path = [] 
        while node != self.union_root[node] : 
            path.append(node) 
            node = self.union_root[node]
        root = node 
        for n in path : self.union_root[n] = root 
        return root 

    # 將兩個連通分量合併
    def union(self,  p : int , q : int):

        root_p = self.find(p)
        root_q = self.find(q) 

        # 已經是同個根 
        if root_p == root_q : return False
        
        
        # 如果根不同就比較兩邊的重 , 決定誰合併誰 
        if self.union_tree_weight[root_p] >= self.union_tree_weight[root_q] : 
            self.union_root[root_q] = root_p 
            self.union_tree_weight[root_p] += self.union_tree_weight[root_q] 
        else : 
            self.union_root[root_p] = root_q 
            self.union_tree_weight[root_q] += self.union_tree_weight[root_p]
        
        # 獨立連通分量總數 -1 
        self.count -= 1 

        return True 

    
    def is_connected(self,p:int , q:int)-> bool : 
        if self.find(p) == self.find(q) : return True 
        else : return False 
    
    def get_union_count(self): return self.count


class Solution : 

    def number_of_connected(self, n , edges ):  

        # 先初始化 union find 資料結構 , 把 edge 送進去連接. 最後看剩下幾塊獨立分量
        union_find = UnionFind(size = n)
        for ai , bi in edges : 
            union_find.union(ai , bi)
        
        return union_find.get_union_count()