"""
    Two Sum · LeetCode 1 · 🟩 Easy
    URL : https://leetcode.com/problems/two-sum/

    題意 :
    給定一個整數陣列 nums 和一個整數 target。
    請找出陣列中「兩個數字」，使其相加等於 target，回傳這兩個數字的 index。
    同一個元素不能使用兩次，題目保證恰好存在一組解，回傳的 index 順序不限。

    Constraint :
    2 <= nums.length <= 10^4
    -10^9 <= nums[i] <= 10^9
    -10^9 <= target <= 10^9
    只會有一個有效答案

    思路 :
    Leet Code 第一題 , 已知同一個元素不能用兩次,但沒說陣列裡面沒有重複出現的數字. 
    只會有一個有效答案表示數字不重複!? 
    [1,4,4] 要湊 8 

    走邊建立 Hashmap 邊查詢的方案 , 時間與空間剛好都是 O(N) 

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        hashmap = dict() 

        for i in range(len(nums)) : 

            num = nums[i] 

            if target - num in hashmap : return [i , hashmap[target - num]]

            hashmap[num] = i 
        
        return -1
        