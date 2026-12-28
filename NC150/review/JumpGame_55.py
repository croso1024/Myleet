"""
    題意 :
    給定一個非負整數陣列 nums。一開始站在第一個位置。
    nums[i] 表示從下標 i 最多可以往右跳幾個位置。
    若能到達最後一個下標,回傳 True,否則回傳 False。

    LeetCode 55 · Medium
    URL : https://leetcode.com/problems/jump-game/

    Example :
    nums = [2,3,1,1,4] -> True
    nums = [3,2,1,0,4] -> False

    Constraint :
    1 <= nums.length <= 10^4
    0 <= nums[i] <= 10^5

    思路 :
    Trivial , 在走的過程中逐步擴展當前最大可走的格子即可.
    時間複雜度 O(N) , 空間 O(1)



    複習評語 :
"""

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        size = len(nums) 
        reachable = 0 
        index = 0 

        while index <= reachable : 

            if reachable >= size - 1 : return True 

            reachable = max(reachable , index + nums[index])
            index += 1 

        return True if reachable >= size - 1 else False 



        