"""
    題意 :
    一棵樹是連通、而且沒有環的無向圖。
    這張圖一開始是 n 個節點(編號 1 到 n)的樹,之後多加了一條原本不存在的邊。
    edges[i] = [ai, bi] 表示節點 ai 與 bi 之間有一條邊。edges 的長度就是 n。

    回傳一條可以刪掉的邊,刪掉之後剩下的圖仍是一棵 n 個節點的樹。
    若有多條邊都可以刪,回傳在 edges 裡出現得最晚的那一條。

    LeetCode 684 · Medium
    URL : https://leetcode.com/problems/redundant-connection/

    Example :
    edges = [[1,2],[1,3],[2,3]]                 -> [2,3]
    edges = [[1,2],[2,3],[3,4],[1,4],[1,5]]     -> [1,4]

    Constraint :
    n == edges.length
    3 <= n <= 1000
    edges[i].length == 2
    1 <= ai < bi <= n
    沒有重複的邊
    給定的圖是連通的

    思路 :
    算連通分量的題 ,  給定節點有 n 個 , edge 也有 n 個, 每個 edge 連接不同節點. 
    移除掉某個多餘的 edge , 可以讓其從 Graph 變成 Tree , 基本上就是拿掉 loop 
    
    用 Union Find 算法維護連通分量 ,  Edge 進來之後檢查要連接的兩塊是否尚未連接 , 
    => 是 : 連接 , 整張圖的連通分量也跟著少1
    => 否(已經連接) : 代表這條 Edge 是多餘的 , "又因為只有 N 條 Edge, 第一次遇到多餘的這一條就會是解"

    時間複雜度 : 
    - Union Find 建立 O(N) , 
    - 每一次檢查聯通 O(1), 做聯通 O(1) ( 包含壓縮 Union Find 子樹高度後 ) 
    要做 N 次聯通 , 故時間複雜度 O(N) 

    複習評語 :
    Union Find 的標準題
"""

class UnionFind : 

    # n : 節點數
    def __init__(self,n:int): 
        # 初始連通分量
        self.count = n 
        # 初始的 root , 每個連通分量都指向自己
        self.union_root = [i for i in range(n)]
        # 連通分量的大小,用來判斷誰合併誰
        self.union_weight = [1 for i in range(n)]
    
    # 尋找 root , 順便壓縮
    def _find(self,p:int): 
        while p != self.union_root[p] :
            self.union_root[p] = self.union_root [ self.union_root[p] ] 
            p = self.union_root[p] 
        return p 

    # 回傳 bool : True表示有連接成功 , False表示已經連接過了,連接失敗
    def connect(self,p:int,q:int)-> bool:
        root_p = self._find(p)
        root_q = self._find(q) 
        if root_p == root_q : return False 
        # 確定要做連接. 則依據大小
        if self.union_weight[root_p] >= self.union_weight[root_q] : 
            self.union_root[root_q] = root_p 
            self.union_weight[root_p] += self.union_weight[root_q] 
        else : 
            self.union_root[root_p] = root_q 
            self.union_weight[root_q] += self.union_weight[root_p]
        self.count -= 1 
        return True 
        
    def get_count(self): return self.count


class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:

        nodes = len(edges) 
        union_find = UnionFind( n = nodes ) 

        # 開始連接 Edge , 直到遇見 connect 失敗 : 
        for ai , bi in edges : 

            success = union_find.connect(ai-1,bi-1)
            if not success : return [ai,bi] 
        
        return -1 
        