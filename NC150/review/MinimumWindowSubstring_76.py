"""
    Minimum Window Substring · LeetCode 76 · 🟥 Hard
    URL : https://leetcode.com/problems/minimum-window-substring/

    題意 :
    給定字串 s (長度 m) 與 t (長度 n),回傳 s 中「最小的子字串(substring,需連續)」,
    使該窗口包含 t 的所有字元(含重複次數)。若不存在則回傳空字串 ""。
    題目保證答案唯一。

    LeetCode 76 · Hard

    Example :
    s = "ADOBECODEBANC", t = "ABC" -> "BANC"
    s = "a",             t = "a"   -> "a"
    s = "a",             t = "aa"  -> ""     (s 只有一個 'a',湊不出兩個)

    Constraint :
    m == s.length , n == t.length
    1 <= m, n <= 10^5
    s 與 t 由大小寫英文字母組成 (大小寫視為不同字元)

    Follow up : 能否做到 O(m + n)?

    思路 :
    這一題很直覺的是用 Sliding Window 來解. 只是要想一下 , 該如何比對當前窗口是否滿足答案.  
    尚未滿足答案就增大窗口 , 已經滿足就縮小直到不滿足. 
    因此判斷是否滿足的機制很重要. 已知 s / t 都是大小寫英文字母。 用字典來儲存窗口的話就是 O(W) , W = 52 英文字母數. 每一次的比較也是 O(W). 

    因此裸走 Sliding Window , 每次 Evaludate 就是 O(W) , 雙指標走一輪 , 最多評估 N 次. 時間複雜度為 O(NW) , 
    要優化時間複雜度就得要加速評估的速度 , 那要儲存的應該就是距離的差異. 
    用一個常數儲存當前 window 內距離湊滿還差幾個 , 這樣應該就能更快處理 Evaluate 

    這樣時間複雜度 O(N) , 空間 O(W)


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
    這一題概念不難 , 就是實作複雜度要把控好. 
"""


class Solution:
    def minWindow(self, s: str, t: str) -> str:

        target_window = {} 
        minmum_substring = "" 
        minmum_substring_length = float("inf")
        for char in t : 
            if char in target_window : target_window[char] += 1 
            else : target_window[char] = 1 
        
        # 走雙指標. 
        size = len(s) 
        left , right = 0 , 0 
        cur_window = {} 
        # 儲存當前 window 距離 t 的差值. 
        diff  = len(t) 

        while right < size : 

            char = s[right] 
            
            if char in cur_window: cur_window[char] += 1 
            else : cur_window[char] = 1 

            # 如果這個值是在 target window 內的 , 而且 cur_window 還沒超出 target window , 代表距離更近了 
            # e.g target  要兩個 A , 此這次新增到 cur 是第一個or第二個 A , 那距離 -1 ,第三個就不用再減 
            if char in target_window and cur_window[char] <= target_window[char] : diff -= 1 
            right += 1 

            # 如果當前視窗已經滿足 , 就來 evaluate 一次最小子字串 :

            while diff == 0 and left < right : 

                # 先 Evaluate , 視窗內的字數 = right - left , 並更新答案
                if right - left < minmum_substring_length  : 
                    minmum_substring = s[left:right]
                    minmum_substring_length = right - left 
                    
                # 移除字元
                remove_char = s[left] 
                cur_window[remove_char] -= 1 
                if remove_char in target_window and cur_window[remove_char] < target_window[remove_char] : diff += 1 
                left += 1 
        
        return minmum_substring
                





        