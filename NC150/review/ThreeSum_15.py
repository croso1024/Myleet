"""
    3Sum · LeetCode 15 · 🟨 Med
    URL : https://leetcode.com/problems/3sum/

    題意 :
    給定一個整數陣列 nums,找出所有 i != j != k 且 nums[i] + nums[j] + nums[k] == 0 的
    三元組(triplet),結果不可包含重複的三元組。
    要回傳的是數值的陣列而不是 index 陣列,順序不拘。

    Example :
    nums = [-1,0,1,2,-1,-4] -> [[-1,-1,2],[-1,0,1]]
    nums = [0,1,1]          -> []
    nums = [0,0,0]          -> [[0,0,0]]

    Constraint :
    3 <= nums.length <= 3000
    -10^5 <= nums[i] <= 10^5

    思路 :
    這題要的是回傳數值組 , 不是 index 
    如果先錨定某個數然後開始做 Two Sum , 每一次錨定都要開銷 O(N) 時間搜索,時間不可能壓到O(N^2)以下 , 加上O(N)空間 , 而且這一題數字可能會重複. 
    如果先做 Sorting , 從錨定數字開始走雙指標掃描. 這樣也開銷 O(N) , 但可以不需要額外空間

    時間複雜度 O(NLogN) + O(N^2) => O(N^2) 
    空間複雜度 O(C) ( 除了解答外額外使用 O(C) )

    複習評語 :
"""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        nums.sort() 
        size = len(nums) 
        results = [] 

        anchor = 0 
        
        while anchor < size : 

            left = anchor + 1 
            right = size - 1 

            while left < right : 
                anchor_val = nums[anchor]
                left_val = nums[left]
                right_val = nums[right] 
                total = nums[anchor] + nums[left] + nums[right]
                if total  == 0 :
                    results.append([anchor_val , left_val , right_val]) 

                    left += 1 
                    while left < right and  nums[left] == nums[left-1] :
                        left += 1  
                    
                    right -= 1 
                    while left < right and nums[right] == nums[right+1] : 
                        right -= 1 
                        
                elif total > 0  : 
                    right -= 1 

                else : 
                    left += 1 
       
            
            # 出來之後換成 anchor 往前走
            anchor += 1 
            while anchor < size and nums[anchor] == nums[anchor-1]  : 
                anchor += 1 
        
        return results




s = Solution()
print(s.threeSum( [-1,-1,0,1,2,-1,-4])) 
print(s.threeSum( [0,0,1,2,-1])) 
print(s.threeSum( [0,0,1,0,0,2,-1])) 