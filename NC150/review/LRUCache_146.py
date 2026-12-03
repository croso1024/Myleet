"""
    題意 :
    設計一個符合 Least Recently Used (LRU) 淘汰策略的 cache。

    實作 LRUCache class :
      - LRUCache(capacity)   以正整數 capacity 初始化
      - get(key) -> int       key 存在則回傳對應 value,否則回傳 -1
      - put(key, value)       key 已存在則更新 value;否則插入這組 key-value。
                              若插入後 key 數量超過 capacity,淘汰最久沒被使用的 key

    get 與 put 都必須是平均 O(1) 時間複雜度。
    get 命中、以及 put 更新既有 key,都算一次「使用」,會把該 key 變成最近使用。

    LeetCode 146 · Medium
    URL : https://leetcode.com/problems/lru-cache/

    Example :
    操作   ["LRUCache","put","put","get","put","get","put","get","get","get"]
    參數   [[2],       [1,1],[2,2],[1],  [3,3],[2],  [4,4],[1],  [3],  [4]]
    輸出   [null,      null, null, 1,    null, -1,  null, -1,   3,    4]

    Constraint :
    1 <= capacity <= 3000
    0 <= key <= 10^4
    0 <= value <= 10^5
    get 與 put 的總呼叫次數最多 2 * 10^5

    思路 :

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
