"""
    題意 :
    給定整數陣列 nums,找出總和最大的連續子陣列,回傳該總和。
    子陣列至少包含一個元素,空陣列不算。

    LeetCode 53 · Medium
    URL : https://leetcode.com/problems/maximum-subarray/

    Example :
    nums = [-2,1,-3,4,-1,2,1,-5,4] -> 6
    nums = [1]                     -> 1
    nums = [5,4,-1,7,8]            -> 23

    Constraint :
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4

    思路 :
    直覺看上會是 1D DP , 設 dp[i] 是以 nums[i] 結尾的最大子陣列.
    
    則 dp[i] = dp[i-1] + nums[i] or nums[i] , 答案則等於 max(dp). 先思考一下可能的  Edge Case. 
    dp[0] = nums[0] , 因為不能用空陣列. 

    以上述狀態轉移式加上狀態壓縮 , 時間複雜度為 O(N) , 空間為 O(1) 


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

from typing import List 
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        biggest_subarray_sum = nums[0] 

        prev = nums[0] 
        for i in range(1 , len(nums)): 

            cur = max( nums[i] , prev + nums[i] )
            biggest_subarray_sum = max(biggest_subarray_sum , cur ) 
            prev = cur 
        
        return biggest_subarray_sum



