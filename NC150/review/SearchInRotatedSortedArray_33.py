"""
    題意 :
    有一個「升序排列」且元素皆相異的整數陣列 nums。
    在傳入函式之前,它可能已在某個未知的樞紐(pivot)index k(1 <= k < nums.length)被旋轉,
    使得結果變成 :
        [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]

    例如 [0,1,2,4,5,6,7] 在 pivot index 3 旋轉後,會變成 [4,5,6,7,0,1,2]。

    給定旋轉後的 nums 與整數 target,若 target 存在於 nums 中回傳其 index,否則回傳 -1。

    必須寫出 O(log n) 的演算法。

    LeetCode 33 · Medium
    URL : https://leetcode.com/problems/search-in-rotated-sorted-array/

    Example :
    nums = [4,5,6,7,0,1,2], target = 0 -> 4
    nums = [4,5,6,7,0,1,2], target = 3 -> -1
    nums = [1],             target = 0 -> -1

    Constraint :
    1 <= nums.length <= 5000
    -10^4 <= nums[i] <= 10^4
    nums 中所有整數皆相異
    nums 為升序排列,且「可能」被旋轉過(也可能沒有)
    -10^4 <= target <= 10^4

    思路 :

    一眼看得出是 binary Search , 但重點是這裡有旋轉過. 已知尚未旋轉前是由低到高. 
    旋轉一次之後必然是以下形狀. 這一題的關鍵應該在怎樣縮小解空間,才能做到O(logN)
      - 
     -
    -
         -
        -


    left , right 雙指標的位置能告訴我們現在在哪一段!? 
    -> 左低右高 , 當前區段是標準的 Binary Search 了.
    -> 左高右低 , 中間必然有斷點. , mid 可能高於左 , 也可能低於右.

    時間複雜度 O(logN) , 空間O(1)


    複雜度 : Time O(?) / Space O(?)

    複習評語 : 這一題的大致框架很直覺就解出來了,是後續的Edge Case , 也就是中間有斷點的情況下, mid/target潛在有六種情況的後兩種, 以及全部沒走到時可能就是 -1 這件事.
    再來就是對於等號的細節處理. 這題大概就在考這部分
"""

from typing import List 

class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left , right = 0 , len(nums) - 1 

        while left <= right :  

            mid = left + (right-left)//2  
            v_left = nums[left]
            v_right = nums[right]
            v_mid = nums[mid] 

            if v_mid == target : return mid 

            # 標準的 BS 
            if v_left < v_right : 

                if v_mid > target : 
                    right = mid - 1 
                else : 
                    left = mid + 1 
            
            # 中間出現了斷點. 
            else : 

                if v_mid > target >= v_left : 
                    right = mid - 1 
                elif target > v_mid >= v_left : 
                    left = mid + 1 
                elif target < v_mid <= v_right : 
                    right = mid - 1 
                elif v_mid < target <= v_right : 
                    left = mid + 1 

                elif v_mid >= v_left >= v_right >= target : 
                    left = mid + 1 
                elif target >= v_left >= v_right >= v_mid : 
                    right = mid - 1 
                else : 
                    return -1 

        return -1 