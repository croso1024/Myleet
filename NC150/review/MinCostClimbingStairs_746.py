"""
    題意 :
    cost[i] 是第 i 階樓梯的費用。付了這一階的費用後,可以再往上爬 1 階或 2 階。
    可以從第 0 階或第 1 階開始。
    樓頂在最後一階的再上面。
    回傳到樓頂的最低費用。

    LeetCode 746 · Easy
    URL : https://leetcode.com/problems/min-cost-climbing-stairs/

    Example :
    cost = [10,15,20] -> 15
    cost = [1,100,1,1,1,100,1,1,100,1] -> 6

    Constraint :
    2 <= cost.length <= 1000
    0 <= cost[i] <= 999

    思路 :
    DP , 定義狀態 dp[i] 從第 i 格要往上走的話,最少的 Cost , 
    則狀態轉移函數 :  dp[i] = cost[i] + min ( dp[i-1]  , dp[i-2] ) # 要在第i格往上走, 就要付該格的錢,跟能到該格最便宜的錢
    Init Case : dp[0] = cost[0] , dp[1] = cost[1] , 
    Given cost.length >= 2 , 
    做狀態壓縮 , 只留前兩個狀態 => 空間O(C) , 走訪一輪 => 時間 O(N) , N ~= cost.length 

    複雜度 : Time O(?) / Space O(?)

    複習評語 : 蠻直覺簡單的
"""

class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:

        two_step_before = cost[0] 
        one_step_before = cost[1]

        for i in range(2 , len(cost)) : 

            minimum_cost_start_from_ith = cost[i] + min(two_step_before , one_step_before) 
            two_step_before , one_step_before = one_step_before , minimum_cost_start_from_ith 
        
        return min(one_step_before , two_step_before)







        
        