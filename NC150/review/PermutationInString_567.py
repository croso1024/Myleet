"""
    Permutation In String · LeetCode 567 · 🟨 Med
    URL : https://leetcode.com/problems/permutation-in-string/

    題意 :
    給定兩個字串 s1 與 s2,若 s2 包含 s1 的任一個排列(permutation)作為子字串,
    回傳 True,否則回傳 False。
    換句話說:s1 的某個排列是否為 s2 的 substring(需連續)。

    LeetCode 567 · Medium

    Example :
    s1 = "ab", s2 = "eidbaooo" -> True   (s2 含有 "ba")
    s1 = "ab", s2 = "eidboaoo" -> False

    Constraint :
    1 <= s1.length, s2.length <= 10^4
    s1 與 s2 僅由小寫英文字母組成

    思路 :
    這一題需要 s2 當中連續出現 s1 的任意排列. 我的理解是 , 有一個長度剛好等於 s1 的 windows ,
    其囊括s2的內容剛好等於s1 

    以題目的例子來說 ,  
    eid'ba'ooo 剛好囊刮了 s1 所有的元素 : a x 1 + b x 1 
    因此這一題我認為可以用固定窗口去掃. 
    設 N = len(s1) , M = len(s2) 

    時間複雜度就是 O(M-N) , 也就是要掃的次數. 但初始化目標 target_window 的過程是 O(M) 
    空間複雜度 , 我們需要儲存一個可用字典大小的 Dict 作為參照,以及變數來追蹤當前的差異. 
    空間複雜度為 O(D) 

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        window_size = len(s1) 
        # 當前視窗內的內容與 s1 的差值
        diff = len(s1) 
        cur_window = {} 
        # target_window 是目標 s1 裡面每一個字元出現的次數
        target_window = {} 
        for char in s1 :
            if char not in target_window : target_window[char] = 0 
            target_window[char] += 1 
        
        # 開始走 Sliding Window 

        left , right = 0 , 0 

        while right < len(s2) : 

            char = s2[right]
            if char not in cur_window : cur_window[char] = 0 
            cur_window[char] += 1 
            right += 1 

            # 如果添加完成後 <= target window 內相同字元,表示這一次的添加讓 windows 內更接近s1
            if char in target_window and  cur_window[char] <= target_window[char] : 
                diff -= 1 
            
            if diff == 0 : return True 

            # 收縮 window 
            while left < right and right - left == window_size : 
                removed_char = s2[left] 
                cur_window[removed_char] -= 1 
                if  removed_char in target_window and cur_window[removed_char] < target_window[removed_char] : 
                    diff += 1 
                left += 1 
        
        return False 


            



        