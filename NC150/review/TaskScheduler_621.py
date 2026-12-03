"""
    題意 :
    給定一組 CPU 任務 tasks,每個任務用大寫字母 A 到 Z 表示,
    以及一個冷卻時間 n。每個時間單位可以完成一個任務。

    相同任務兩次執行之間,至少要隔 n 個時間單位。
    這中間可以做別的任務,也可以閒置(idle)。
    任務的執行順序可以自己排。

    回傳完成所有任務所需的最少時間單位。

    LeetCode 621 · Medium
    URL : https://leetcode.com/problems/task-scheduler/

    Example :
    tasks = ["A","A","A","B","B","B"], n = 2 -> 8
    一種排法: A -> B -> idle -> A -> B -> idle -> A -> B

    tasks = ["A","C","A","B","D","B"], n = 1 -> 6
    tasks = ["A","A","A","B","B","B"], n = 0 -> 6

    Constraint :
    1 <= tasks.length <= 10^4
    tasks[i] 是大寫英文字母
    0 <= n <= 100

    思路 :

    直覺想法是走 Heap , Heap 內的節點儲存 "該任務剩餘總數" & "下一次可以做該任務的時間" , 
    讓最近可以開始做任務且任務剩餘數最多的節點優先處理. 

    以這個方案 , 需要走 O(NlogN) 來建立 Heap , 但由於字母只有 26 個 , 這裡的 N 實際上是 26. , 空間也是固定 26. 
    因此定義一個 "W" , 代表任務空間的總任務類型數. , 時間複雜度為 O(WlogW) , 空間為 O(W). 
    後續解任務需要彈出 , 放回任務 T 次, 每一次操作 LogW , 時間複雜度為  O(TlogW) , 在 W = 26 的情況下空間不會爆
    === 上述方法會有問題 , 如果彈出的是下一次可做時間為主,那可能出現某個多次重複的任務實際上要被交替處理　 e.g. [A,A,A,B,C,D] 這樣的情況下 , BCD的可處理時間都是 t=0 , 但實務上需要把A穿插做. 

    
    考慮到這點後,這一題就變成 : 
    "從當前 t 可以做的那群,拿出次數最多的" , 做完之後 t+1 , 再從冷卻中的任務中拿出可以被放回來的. 需要兩堆 Heap 
    每一堆 Heap 同樣採用任務數 W. 空間仍然是 O(W) (任務在兩個Heap之間移動) ,
    時間複雜度上 : 建立初始的可做Heap : O(WlogW) ,後續維護的操作仍然是  T 次操作 , 每一次 logW O(TlogW)


    複習評語 :
"""

from typing import List ,Dict
from heapq import heappop , heappush 


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        task_dict = {} 
        for task in tasks : 
            if task in task_dict : 
                task_dict[task] += 1 
            else : 
                task_dict[task] = 1 

        # 建立初始任務 heap 與存放冷卻任務的 Heap , 兩者比大小方式不同 
        
        # 儲存 ( -1 * count , task ) , 讓剩餘最多的在內 
        available_heap = [] 
        # 儲存 ( next_available , task ) , 讓最早可以被放出來的在內 
        coldown_heap = [] 

        # 灌注初始資料到 available_heap 
        for task  , count in task_dict.items() : heappush(available_heap , ( -1 * count , task )) 

        t = 0 
        
        # 只要這兩個 heap 沒有全部消化完就繼續 
        while available_heap or coldown_heap : 

            if available_heap : 

                _ , task = heappop(available_heap) 
                task_dict[task] -= 1 
                t += 1 

                # 如果任務還有 , 就要丟回冷卻池 
                if task_dict[task] > 0 : 
                    heappush(coldown_heap , (  t + n  , task ))  
            
            else : 
                # 如果沒有可用任務 , 那直接跳轉到冷卻池最新的時間點. 
                t = coldown_heap[0][0] 

            # 檢查冷卻池有沒有可以出來的任務丟進可用池
            while coldown_heap and coldown_heap[0][0] <= t : 
                
                _ , task = heappop(coldown_heap) 
                heappush(available_heap , ( -1 * task_dict[task] , task ) ) 

        return t 




