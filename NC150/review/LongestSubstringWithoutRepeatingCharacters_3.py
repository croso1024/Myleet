"""
    Longest Substring Without Repeating Characters · LeetCode 3 · 🟨 Med
    URL : https://leetcode.com/problems/longest-substring-without-repeating-characters/

    題意 :
    給定字串 s，找出其中不含重複字元的最長「子字串」（substring，需連續）的長度。

    Constraint :
    0 <= s.length <= 10^5
    s 由英文字母、數字、符號和空白組成

    思路 :

    這一題直覺上是做 Sliding Windows , 去維護窗口內所有字母只出現一次這件事.
    這樣時間複雜度會是 O(N) 

    會想用一個 counter 去紀錄每一個元素在窗口內的次數. 
    擴充窗口的過程中如果遇到某個元素出現第二次,那就要縮小窗口直到那個超過一次的目標被移除. 
    空間複雜度等於字元集的大小

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        size = len(s) 
        left , right = 0 , 0 
        maximum_length = 0 

        # 紀錄當前窗口內的元素與出現次數
        window = {}    

        while right < size : 

            element = s[right] 
            right += 1 
            
            # 把元素加入窗口 , 
            if element not in window : window[element] = 0 

            # 如果觸發有重複,就縮減直到沒有重複 ( 就是縮減直到踢出 duplicate element  )
            while window[element] == 1 : 
                removed_element = s[left] 
                window[removed_element] -= 1 
                left += 1 

            window[element] += 1 

            # 更新答案 : 
            maximum_length = max(maximum_length , right - left) 

        return maximum_length      

        