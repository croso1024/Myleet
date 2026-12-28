"""
    題意 :
    一段只含字母 A-Z 的訊息,依下列對應編碼成數字字串:
        'A' -> "1"
        'B' -> "2"
        ...
        'Z' -> "26"

    解碼時,要把數字字串切分成若干段,每一段都必須對應到上表中的某個字母。
    例如 "11106" 可以解成:
        "AAJF" (1 1 10 6)
        "KJF"  (11 10 6)
    但切成 (1 11 06) 不合法,因為 "06" 不在對應表中("6" 才是)。

    給定只含數字的字串 s,回傳解碼方式的總數。
    若完全無法解碼,回傳 0。

    測資保證答案落在 32-bit 整數範圍內。

    LeetCode 91 · Medium
    URL : https://leetcode.com/problems/decode-ways/

    Example :
    s = "12"  -> 2  ("AB" (1 2)、"L" (12))
    s = "226" -> 3  ("BZ" (2 26)、"VF" (22 6)、"BBF" (2 2 6))
    s = "06"  -> 0  ("06" 不在對應表中)

    Constraint :
    1 <= s.length <= 100
    s 只含數字,且可能有前導 0

    思路 :
    這一題直覺上看起來像是走 DP 處理, 要計算給定字串下有幾種 Decode 方式. 
    合法值只有 1 ~ 26 來對應英文 A ~ Z 
    因此最多使用兩個 digit , 且 01 / 29 / 31 這種都無法 Decode. 

    想像 dp 的狀態轉移 , dp[i] 為使用字串 s[:i+1] 的情況下有幾種 decode 方法. 

    dp[0] 要看 s[0] , s[0] 則必然不可以為 0 ,  因為這樣無解. 所以 s[0] 一定是 1 ~ 9 , dp[0] = 1 
    從 dp[i] i >= 1 開始要仔細考慮 , 
    - 如果 s[i] 可以被獨立 Decode , 也能和前一個數字合併 Decode : dp[i-1] + dp[i-2] if i >= 2 else dp[i-1] 
    - 如果 s[i] 必須與前一個數值合併才能 Decode : dp[i-1] 
    - 如果 s[i] 只能自己 Decode : dp[i-1]

    e.g 首位 s[0] 是 2 : dp[0] = 1 
    s[1] = 1 : dp[1] = 2 ( 可以自己 decode , 也可以合併 ) , 如果 s[2] = 2 , 那就是 3 ( 2/2/2 , 22/2 , 2/22 )
    s[1] = 0 : dp[1] = 1 ( 只能跟前一個合併 )
    s[1] = 9 : dp[1] = 1 ( 只能自己合併 )

    時間複雜度為 O(N) , 空間複雜度做空間壓縮後為 O(C)

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
    不難 , 需要思考一下可能的狀態轉移,然後細節非常多

"""
class Solution:
    def numDecodings(self, s: str) -> int:

        if s[0] == "0" : return 0 
        prev_1 = 1 # s[0] 必然為 1 ~ 9 , 只能 decode 為一種
        prev_2 = 1 

        for i in range( 1, len(s) ): 

            cur_digit = int(s[i])
            prev_digit = int(s[i-1])
            temp = prev_1 
            # 判定與前一個字元的關係 :

            # 11 ~ 19 , 21~26
            if (prev_digit == 1 and 1 <= cur_digit <= 9) or (prev_digit == 2 and 1 <= cur_digit <= 6) :
                prev_1 = prev_1 + prev_2 
                prev_2 = temp 

            # 10 / 20 
            elif (prev_digit == 1 and cur_digit == 0) or (prev_digit == 2 and cur_digit == 0): 
                prev_1 = prev_2 
                prev_2 = temp 
            # 1 ~ 9 
            elif ( prev_digit == 0 and 1<=cur_digit<=9) : 
                prev_1 = prev_1 
                prev_2 = temp 
            elif (prev_digit == 0 and cur_digit == 0): return 0 
            elif (cur_digit == 0 and prev_digit > 2) : return 0 
            elif ( 10 * prev_digit + cur_digit > 26  ): 
                prev_1 = prev_1 
                prev_2 = temp 

        return prev_1 


        