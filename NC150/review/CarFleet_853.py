"""
    題意 :
    有 n 台車在同一條「單線道」上,朝同一個終點前進,終點在 target 英里處。

    給定兩個長度為 n 的陣列 :
      - position[i] : 第 i 台車目前的位置
      - speed[i]    : 第 i 台車的速度(英里/小時)

    規則 :
      - 車子永遠不能超越前方的車。
      - 但可以追上前車,追上後兩車「保險桿貼保險桿」以較慢那台的速度前進。
      - 「車隊(car fleet)」是一組位置相同、速度相同、且非空的車。單獨一台車也算一個車隊。
      - 若某台車在「終點這一刻」才追上前面的車隊,仍然算同一個車隊。

    回傳最後會抵達終點的車隊數量。

    LeetCode 853 · Medium
    URL : https://leetcode.com/problems/car-fleet/

    Example :
    target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3] -> 3
    target = 10, position = [3],          speed = [3]         -> 1
    target = 100, position = [0,2,4],     speed = [4,2,1]     -> 1

    Constraint :
    n == position.length == speed.length
    1 <= n <= 10^5
    0 < target <= 10^6
    0 <= position[i] < target
    position 中所有值皆相異
    0 < speed[i] <= 10^6

    思路 :

    這一題我的直覺想法會是做 Sorting , 基於 ( position , speed ) 來排序並倒序
    這樣最接近終點的車先開始算 , 
    如果某台車距離終點的速度大於前一台車(或Fleet) , 就要跟他們合併. 繼續算下一組.
    如果慢於 , 則他自己就是新的 Fleet 的頭. 
    這樣子時間複雜度為 O(NlogN) , 空間複雜度則是 O(N) 


    複習評語 :
"""

from math import ceil 
from typing import List , Dict
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        size = len(position)
        # 開銷 O(NlogN) 時間 + O(N) 空間
        cars = sorted(
            [ (position[i] , speed[i]) for i in range(size) ],
            reverse=True 
          )
        # Car fleets 
        fleets = 1
        cur_arrival_time = None 

        for i in range(  size): 
            
            cur_posision = cars[i][0] 
            cur_speed = cars[i][1] 
            distance = target - cur_posision 
            
            if cur_arrival_time is None : 
                
                cur_arrival_time = distance / cur_speed
                continue 
                
            # 比較一下當前這台車能不能追上 Fleet 
            else : 
                
                arrival_time = distance / cur_speed

                # 如果這台車抵達需要的時間小於等於當前 Group 表示會追上 
                # 那就是併組 , 這台車跟隨前面大團.
                if arrival_time <= cur_arrival_time : 
                    pass 
                
                # 如果當前車要更久 , 那前一團就可以出去. 
                # 這台車會成為新的一團
                else :
                    fleets += 1 
                    cur_arrival_time = arrival_time 

        return fleets


s = Solution() 
r  = s.carFleet(
    target = 10 , 
    position=[8,3,7,4,6,5] , speed=[4,4,4,4,4,4]
)
print(r)