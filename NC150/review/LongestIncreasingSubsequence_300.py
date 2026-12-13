"""
    題意 :
    給定一個整數陣列 nums。
    回傳最長嚴格遞增子序列的長度。
    子序列不必連續,但留下的數字必須保持原本的相對順序。

    LeetCode 300 · Medium
    URL : https://leetcode.com/problems/longest-increasing-subsequence/

    Example :
    nums = [10,9,2,5,3,7,101,18] -> 4
    nums = [0,1,0,3,2,3]         -> 4
    nums = [7,7,7,7]             -> 1

    Constraint :
    1 <= nums.length <= 2500
    -10^4 <= nums[i] <= 10^4

    思路 :

    這一題蠻直覺的 1D DP, Navie 的解決方案是dp[i]表示以 nums[i]結尾的數字作為子序列尾巴時,
    可以做到的最長子序列.

    dp[i] 應該等於 dp[0] ~ dp[i-1] 範圍內 , 所有 nums[0] ~ nums[i-1] < nums[i] 對應的dp值+1
    但這樣做的時間複雜度相當於 O(N^2) , 儲存為 O(N). 
    可以先採用此解法作為第一組

    解法二觀察出自另外一個角度 , 將 dp[i] 表示為到目前為止長度為 i 的 subsequence 的代表.
    也就是走到目前為止,長度i的Subsequence 最小可以用誰結尾
    那這樣就可以構建出這張表. 

    讀入	長度 1 的代表	長度 2 的代表	長度 3 的代表
    2	2	
    5	2   5
    3	2   3
    7	2   3   7
    1	1   3   7 
    4	1   3   4 


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

from typing import List 
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        dp = [None for i in range(len(nums))] 
        # Given nums.length >= 1 , dp[0] 必然是1
        dp[0] = 1 

        for i in range(1 , len(nums)) : 
            cur = nums[i] 
            longest_subarray_size = 1
            for j in range(i) : 
                if cur > nums[j] and dp[j] + 1 > longest_subarray_size : 
                    longest_subarray_size = dp[j] + 1 

            dp[i] = longest_subarray_size
        
        return max(dp)




from typing import List 
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        temp = [] 

        # 開始走 loop 探索每一個 num , 
        # 要找出該 nums 可以抵達的最大長度,就看 dp 內到目前為止有累積到多少長度. 
        for i in range(len(nums)): 

            num = nums[i] 

            # 做 Binary Search, 找出 temp 內小於 num 值的 index 
            
            left , right = 0 , len(temp) - 1 
            find = None 
            while left <= right :
                mid = left + (right-left) // 2 
                mid_val = temp[mid]

                if mid_val >= num : 
                    right = mid - 1 
                else : 
                    left = mid + 1 


            if not temp : 
                temp.append(num) 
            else : 
                if left == len(temp): 
                    temp.append(num) 
                else : 
                    temp[left] = num 
        
        return len(temp)

s = Solution() 
r = s.lengthOfLIS([2,5,3,7,1,4])
print(r)

            
            




