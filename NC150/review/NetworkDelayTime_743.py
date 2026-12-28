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

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
