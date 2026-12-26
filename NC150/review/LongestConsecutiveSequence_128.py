"""
    Longest Consecutive Sequence · LeetCode 128 · 🟨 Med
    URL : https://leetcode.com/problems/longest-consecutive-sequence/

    題意 :
    Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.
    You must write an algorithm that runs in O(n) time.

    思路 :
    這一題給定了一個 Array , 而且要求 O(N) 的時間複雜度.
    所以直覺上想到的是 , 先把這些值加入 hashset , 
    然後隨手從 hashset pop 值 , 開始往兩端擴散 ( 從 set 當中尋找 i+1 , i-1 ,並且pop掉 , 同時計算長度 ) , 
    中斷之後,再換下一個.

    這樣就能做到時間複雜度 O(N) (所有 element 加入 set 一次 , 被拔掉一次) , 空間 O(N)

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""



class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        hashset = set([ i for i in nums ] ) 
        longest_length = 0

        # 只要 set 還有值就可以擴散 
        while hashset : 

            cur_length = 1 
            num = hashset.pop() 
            l_probe = 1 
            r_probe = 1 

            while num - l_probe in hashset : 
                cur_length += 1 
                hashset.remove( num - l_probe ) 
                l_probe += 1  
            
            while num + r_probe in hashset : 
                cur_length += 1 
                hashset.remove( num + r_probe ) 
                r_probe += 1 
            
            longest_length = max(longest_length , cur_length)

        return longest_length

        