"""
    題意 :
    爬 n 階樓梯,每次可以爬 1 階或 2 階。
    回傳有多少種不同的爬法可以到達樓頂。
    順序不同就算不同的爬法。

    LeetCode 70 · Easy
    URL : https://leetcode.com/problems/climbing-stairs/

    Example :
    n = 2 -> 2
    n = 3 -> 3

    Constraint :
    1 <= n <= 45

    思路 :
    基礎 DP 題,每次一階或兩階.
    走壓縮DP , 時間複雜度O(N) , 空間O(C).

    狀態轉移函數 : 到達 n 階的方法為 n-1 + n-2 

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""


class Solution:

    def climbStairs(self, n: int) -> int:

        if n == 1 : return 1 
        elif n == 2 : return 2 

        dp = [1,2] 

        for i in range(3 , n+1 ):

            dp[0] , dp[1] = dp[1] , ( dp[0] + dp[1] )

        return dp[-1]

s = Solution() 
print(s.climbStairs(n=3))
print(s.climbStairs(n=5))

        