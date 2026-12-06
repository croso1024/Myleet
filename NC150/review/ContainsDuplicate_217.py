"""
    Contains Duplicate · LeetCode 217 · 🟩 Easy
    URL : https://leetcode.com/problems/contains-duplicate/

    題意 :
    給定整數陣列 nums,若有任何值出現至少兩次就回傳 True,
    所有元素皆相異則回傳 False。

    Example :
    nums = [1,2,3,1]              -> True
    nums = [1,2,3,4]              -> False
    nums = [1,1,1,3,3,4,3,2,4,2]  -> True

    Constraint :
    1 <= nums.length <= 10^5
    -10^9 <= nums[i] <= 10^9

    思路 :
    基礎做法是 Hashset , 需要 O(N) 時間與 O(N) 空間. 
    如果要追空間的話 , 可以先 sorting , 再走訪. 

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

from typing import List 
# Solution 1 : Sorting 
class Solution :
    def containsDuplicate(self,nums:List[int]) -> bool : 

        nums.sort() 
        size = len(nums) 

        cur = nums[0]
        for i in range(1,size): 
            next = nums[i]
            if cur == next : return True 
            cur = next 
        return False 

# Solution 2 : Hashset 
class Solution :
    def containsDuplicate(self,nums:List[int]) -> bool : 

        hashset = set()
        for num in nums : 
            if num in hashset : return True 
            else : hashset.add(num)
        
        return False 