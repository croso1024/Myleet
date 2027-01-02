"""
    題意 :
    給定整數陣列 temperatures 代表每日氣溫,回傳陣列 answer,
    其中 answer[i] 表示「第 i 天之後還要等幾天才會遇到更高的氣溫」。
    若之後沒有任何一天更暖,則 answer[i] = 0。

    注意:「更暖」是嚴格大於,相同溫度不算。

    LeetCode 739 · Medium
    URL : https://leetcode.com/problems/daily-temperatures/

    Example :
    temperatures = [73,74,75,71,69,72,76,73] -> [1,1,4,2,1,1,0,0]
    temperatures = [30,40,50,60]             -> [1,1,1,0]
    temperatures = [30,60,90]                -> [1,1,0]

    Constraint :
    1 <= temperatures.length <= 10^5
    30 <= temperatures[i] <= 100

    思路 :

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
