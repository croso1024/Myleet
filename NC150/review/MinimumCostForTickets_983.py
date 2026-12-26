"""
    題意 :
    你計畫在一年中的某些日子搭火車,這些日子以整數陣列 days 表示,
    每個值介於 1 到 365。

    車票有三種:
        1 日票,售價 costs[0]
        7 日票,售價 costs[1]
        30 日票,售價 costs[2]
    每張票可在對應的連續天數內無限次搭乘。
    例如在第 2 天買 7 日票,可搭乘第 2、3、4、5、6、7、8 天。

    回傳涵蓋 days 中每一個搭車日所需的最低總花費。

    LeetCode 983 · Medium
    URL : https://leetcode.com/problems/minimum-cost-for-tickets/

    Example :
    days = [1,4,6,7,8,20], costs = [2,7,15]                -> 11
        第 1 天買 1 日票(2)、第 3 天買 7 日票(7)、第 20 天買 1 日票(2)
    days = [1,2,3,4,5,6,7,8,9,10,30,31], costs = [2,7,15] -> 17
        第 1 天買 30 日票(15)、第 31 天買 1 日票(2)

    Constraint :
    1 <= days.length <= 365
    1 <= days[i] <= 365
    days 為嚴格遞增
    costs.length == 3
    1 <= costs[i] <= 1000

    思路 :
    要找出在給定的日期中每一天都能搭車,最便宜的買票方式. 
    這一題先討論怎樣設計 dp , 

    假設 dp[i] 表示 , 直到第 i 天所有乘車日期都有買到票的最低開銷.
    dp[0] = 0 
    dp[i] = min(
        dp[i-1] + costs[0] , 
        dp[i-7] + costs[1] , 
        dp[i-30] + costs[2], 
    ) for all i in days 
    dp[i] = dp[i-1] for all i not in days 
    
    對於要搭車的日子 , 最便宜的票價只會從 : 
    - 直到昨天都能搭車的最便宜票價 + 單日票
    - 直到7天前都能搭車的最便宜票價 + 7日票
    - 直到30天前都能搭車的最便宜票價 + 30日票 
    對於不用搭車的日子 , 就直接延續前一個日子就好. 

    dp[i] 的定義是 , 直到第 i 天所有要搭車的日子都能搭車的最便宜票價. 

    時間複雜度 O(N),空間複雜度O(N)

    複習評語 :
    這一題的狀態轉移函數直覺,但如何定義狀態需要仔細思考
"""
class Solution:
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:

        #  dp 陣列初始化到能搭乘到最後一天
        dp = [0 for i in range( days[-1] + 1 ) ]   
        # 初始化第0天為0 
        dp[0] = 0 

        # 接著開始走 , next_day 
        c = 0 
        next_day = days[c] 
        cur = 1 

        while cur <= days[-1] : 

            # 搭車日 : 
            # 選一個最便宜的同時注意不要爆index 
            if cur == next_day : 
                dp[cur] = min(
                    dp[cur-1] + costs[0] , 
                    dp[cur-7] + costs[1] if cur - 7 >= 0 else costs[1] , 
                    dp[cur-30] + costs[2] if cur - 30 >= 0 else costs[2] , 
                ) 
                # 把 next_day 更新一下.
                c += 1 
                next_day = days[c] if c < len(days) else None 

            # 非搭車日 :
            else : 
                dp[cur] = dp[cur-1]

            cur += 1 
        
        return dp[-1]
            

        