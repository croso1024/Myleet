"""
    題意 :
    給定一個有 n 個節點的網路,節點編號 1 到 n。
    times[i] = (ui, vi, wi) 表示一條「有向邊」:訊號從 ui 傳到 vi 需要 wi 單位時間。

    現在從節點 k 發出訊號,回傳「所有節點都收到訊號」所需的最短時間。
    若有任何節點收不到訊號,回傳 -1。

    LeetCode 743 · Medium
    URL : https://leetcode.com/problems/network-delay-time/

    Example :
    times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2 -> 2
    times = [[1,2,1]], n = 2, k = 1                 -> 1
    times = [[1,2,1]], n = 2, k = 2                 -> -1

    Constraint :
    1 <= k <= n <= 100
    1 <= times.length <= 6000
    times[i].length == 3
    1 <= ui, vi <= n
    ui != vi
    0 <= wi <= 100
    所有 (ui, vi) 組合互不重複(沒有重邊)

    思路 :
    這一題直觀上看起來要走 Heap + BFS,
    用 Heap 儲存當前看到的節點裡面 ,要抵達的所需時間.
    然後在 BFS 的過程中,去維護這個heap還有當前的時間指標.

    空間複雜度 , 因為要儲存整張圖,而且 Heap 的儲存也是取決於Edge數量 , 基本上是 O(E) 
    時間複雜度 , 每一個節點只會被踩過一次 , 但踩節點當下會需要把可以探訪的節點加入 , 操作 Heap 本身 O(LogE) 的操作,排出Heap也一樣是 O(LogE) , 
    整體 Heap 的進出就是 O(ElogE) , 佔大部分時間. 

    粗抓整題時間複雜度為 O(ElogE) , 空間也為 O(E)

    複習評語 :
"""

from collections import deque
from heapq import heappop , heappush 
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        
        # 先紀錄整張有向圖
        graph = {i : {} for i in range(1,n+1)} 
        for ui , vi , wi in times : 
            graph[ui][vi] = wi 

        # 準備 Queue,Visited Set , Heap 
        queue = deque() 
        visited = set() 
        heap = []
        # 紀錄當前的時間 
        time_counter = 0 
        queue.append(k)
        visited.add(k) 

        while queue : 

            # 把當前節點可以抵達的目標 , 以當前時間加上 wi 之後加入 Heap 
            # 用來表示下一輪可以抵達的時間
            node = queue.popleft() 

            for next , weight in graph[node].items() : 
                if next in visited :continue
                heappush(heap , ( time_counter + weight , next ))
            
            # 接著檢查當前時間與 heap , 看看有哪些節點可以被納入 queue 
            while heap : 
                reachable_at , next_node = heappop(heap)
                if next_node in visited : continue
                if time_counter < reachable_at : 
                    time_counter = reachable_at 
                queue.append(next_node)
                visited.add(next_node) 
                break 
        
        return time_counter if len(visited) == n else -1 


                

                







        



