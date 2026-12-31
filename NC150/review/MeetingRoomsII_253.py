"""
    題意 :
    給定若干會議的時間區間 intervals,其中 intervals[i] = [starti, endi]。
    回傳要讓所有會議都能召開,最少需要幾間會議室。

    一場會議的結束時間到了,那間會議室就可以給下一場用。
    結束時刻與下一場的開始時刻相同,算同一間可以接上,不需要多開一間。

    LeetCode 253 · Medium
    URL : https://leetcode.com/problems/meeting-rooms-ii/
    ※ 此題在 LeetCode 為 Premium 鎖定題。
      題意採用 NeetCode 的通用敘述。
    免費可練 : https://neetcode.io/problems/meeting-schedule-ii

    Example :
    intervals = [[0,30],[5,10],[15,20]] -> 2
    intervals = [[7,10],[2,4]]          -> 1

    Constraint :
    1 <= intervals.length <= 10^4
    0 <= starti < endi <= 10^6

    思路 :
    這一題的思路會是先走 Sorting , 排序所有的 start_i , end_i ,
    然後我想要用一個 Heap 去維護所有 "已開會議室的結束時間" ,
    一但最快結束的那一間會議室無法滿足下一間要排的 , 就必須開一間新的. 

    按照這個機制 :
    Sorting 本身吃 O(NlogN) 時間, 
    後面維護 Heap , Heap 大小會是總會議室數量,上限為 N , 總共對 N 間會議室做 Heap 操作,每一次 LogN , 故 O(NlogN) ,
    所以總時間複雜度是 O(NlogN) , 
    空間複雜度 , 做 Sorting 是直接對原輸入做 , Heap 本身儲存最多 N 間會議室 , 故為 O(N) 


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

from typing import List , Tuple 
from heapq import heappush , heappop 
class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
      intervals.sort()
      # heap , 存放可用會議室,並維護以 "會議室結束時間" 為內容的 min Heap , 用來快速取出下一間結束的會議室. 
      heap = [] 

      for start , end in intervals : 

        # 如果有已經開過的會議室,就檢查這間會議室是否可以使用 
        if heap and heap[0] <= start : 
          heappop(heap) 
          # 把當前這場會議的結束時間推進去 , 因為這間會議室的結束時間已經變成當前這場會議的結束時間了
          heappush(heap, end)
        
        # 如果沒有會議室或最快結束的會議室仍然趕不上,就得新開會議室
        else : 
          heappush(heap, end) 
      # 回傳最終用了幾間會議室 
      return len(heap) 




test_case = [
  [(0,40),(5,10),(15,20)],
  [(4,9)], 
  [],
]

s = Solution()
for case in test_case : 
  print(s.minMeetingRooms(case))