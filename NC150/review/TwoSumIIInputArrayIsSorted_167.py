"""
    Two Sum II Input Array Is Sorted · LeetCode 167 · 🟨 Med
    URL : https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

    題意 :
    給定一個已經Sorted好的 Array[int] 和一個 target 整數.
    去找到Array中哪兩個數值加總=target ( 題目設計洽有一解 ) ,
    回傳那兩個值在 Array 中的Index ,  注意這是 1-indexed Array , 所以要額外加1

    題目限制僅可使用 Constant space

    Constaint :
    2 <= numbers.length <= 3 * 104
    -1000 <= numbers[i] <= 1000
    numbers is sorted in non-decreasing order.
    -1000 <= target <= 1000
    The tests are generated such that there is exactly one solution.

    思路 :
    題目要求只有 O(1) 的空間複雜度 , 最 Naive 的解法應該就是雙迴圈. 
    時間O(N^2) , 空間O(1) 就能得到解答. 在這一題 10^4 的規模下也或許有可能得的到答案.
    更進一步,應該可以走 Binary Search , 因為題目已經 sorted 過. 
    因此只要給定一個值 i , 就能在剩下的 Sorted Array 當中找 target - i 是否存在. 
    如果這樣走 , 那時間複雜度就可以掉到 O(NlogN) , 空間仍然是 O(N). 
    先實作這一版 binary search 的版本. 

    另一種解法應該是雙指標 , 同時指向兩端開始縮小.
    



    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:


        # left / right 劃定搜索空間 
        def _binary_search( left : int , right : int , find : int ): 
            while left <= right : 

                mid = left + (right-left) // 2 
                mid_value = numbers[mid] 
                # 如果找到,就返回目標的索引
                if mid_value == find : return mid 
                # 如果中值過大或過小,縮小搜索空間. 
                elif mid_value > find : 
                    right = mid - 1 
                elif mid_value < find : 
                    left = mid + 1 
            
            return -1 

        for i in range(len(numbers)) : 

            num = numbers[i]
            find = target - num 

            # 嘗試看看能不能在搜索空間中找得到配對者;
            pair = _binary_search( i + 1  , len(numbers)-1  , find = find )
            if pair == -1 : continue 
            else : 
                # 1-based index
                return [i+1 , pair + 1]

        # Given exacly one solution 
        return [-1,-1]



# 這一題的另一種解法應該是雙指標. 
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        left , right = 0 , len(numbers) - 1 

        while left < right : 

            left_value = numbers[left] 
            right_value = numbers[right] 

            sum_value = left_value + right_value 

            if target == sum_value : 
                return [left+1 , right+1] 
            elif target > sum_value : 
                left += 1 
            else : 
                right -= 1

        # Given exacly one solution 
        return [-1,-1]