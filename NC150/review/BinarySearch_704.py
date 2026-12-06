"""
    題意 :
    給定一個「升序排列」的整數陣列 nums 與整數 target,
    在 nums 中搜尋 target。存在則回傳其 index,否則回傳 -1。

    必須寫出 O(log n) 的演算法。

    LeetCode 704 · Easy
    URL : https://leetcode.com/problems/binary-search/

    Example :
    nums = [-1,0,3,5,9,12], target = 9 -> 4
    nums = [-1,0,3,5,9,12], target = 2 -> -1

    Constraint :
    1 <= nums.length <= 10^4
    -10^4 < nums[i], target < 10^4
    nums 中所有整數皆相異
    nums 為升序排列

    思路 : 標準BS題型, 秒殺

    複雜度 : Time O(?) / Space O(?)

    複習評語 : 就是標準題型,沒什麼好說的
"""
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        
        left , right = 0 , len(nums) - 1 

        while left <= right : 

            mid = left + (right-left) //2 

            mid_value = nums[mid] 

            if mid_value == target : return mid 
            elif mid_value > target : 
                right = mid - 1 
            else : 
                left = mid + 1 
        
        return -1 