"""
    題意 :
    給定兩個字串 word1 與 word2。
    把 word1 變成 word2,每次可以插入、刪除或替換一個字母。
    回傳最少需要幾次操作。

    LeetCode 72 · Medium
    URL : https://leetcode.com/problems/edit-distance/

    Example :
    word1 = "horse",     word2 = "ros"       -> 3
    word1 = "intention", word2 = "execution" -> 5

    Constraint :
    0 <= word1.length, word2.length <= 500
    word1 與 word2 只含小寫英文字母

    思路 :
    典型的 2D DP 題目 , 需要紙筆紀錄會比較好寫, 
    假設 dp[i][j] 等於使用字串 word1[0:i+1] 的範圍 , word2[0:j+1] 的範圍時 , 兩邊變換需要的字元數.
    那可以先填成下表

      h o r s e 
    r 1 2 2 3 4
    o 2 1 2 3 4
    s 3 2 2 2 3

      h o r o e 
    r 1 2 2 3 4
    o 2 1 2 2 3
    s 3 2 2 3 4

      h o r o e 
    o 1 1 2 3 4


    可以發現 , 如果 word1[i] == word2[j] , 那需要的次數其實相當於 dp[i-1][j-1] , 也就是縮一格之前的數值. 
    但如果 i == 0 or j == 0 的情況 , 那 word 也等同於左側或上方的數值  , 或著 +1  , 因為只要等同代表可以省掉一次轉換操作. 
    而對於 i == n , j == 0  /  i == 0 , j == n 的情況 , dp[i][j] 的值至少也不能低於 n 


    複雜度 : 時間複雜度 O(s1 x s2) , 空間 O(s1 x s2) , 但空間應該可以進一步狀態壓縮到 O( min(s1,s2) )
    複習評語 : 標準2D DP , 需要額外處理 i==0 / j==0 後會比較好擴展 dp 
"""
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        if len(word1) == 0 or len(word2) == 0 : 
            return max(len(word1) , len(word2))
        

        s1 = len(word1) 
        s2 = len(word2) 

        dp = [ [None for _ in range(s2)] for _ in range(s1)] 

        # 預先填完第一列/第一排,方便後面計算. 
        dp[0][0] = 0 if word1[0] == word2[0] else 1 
        for i in range(1,s1) : 
            if word1[i] == word2[0] : dp[i][0] = max(i , dp[i-1][0])
            else : dp[i][0] = dp[i-1][0] + 1 

        for j in range(1 , s2) : 

            if word2[j] == word1[0] : dp[0][j] = max(j , dp[0][j-1]) 
            else : dp[0][j] = dp[0][j-1] + 1 


        for i in range(1,s1) : 

            for j in range(1,s2) :   

                w1 = word1[i] 
                w2 = word2[j] 

                if w1 == w2 : dp[i][j] = dp[i-1][j-1] 
                else : dp[i][j] = min(dp[i-1][j] , dp[i][j-1] , dp[i-1][j-1]) + 1 
        return dp[s1-1][s2-1]