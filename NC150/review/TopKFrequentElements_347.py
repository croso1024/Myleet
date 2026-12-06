"""
    Top K Frequent Elements · LeetCode 347 · 🟨 Med
    URL : https://leetcode.com/problems/top-k-frequent-elements/

    題意 :
    Given an integer array nums and an integer k, return the k most frequent elements.
    You may return the answer in any order.

    給定數字陣列和 K,要找出前 K 個出現最多次的元素。

    Example :
    nums = [1,1,1,2,2,3], k = 2 -> [1,2]
    nums = [1],           k = 1 -> [1]

    Constraint :
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    k is in the range [1, the number of unique elements in the array].
    It is guaranteed that the answer is unique.

    Follow up : 時間複雜度必須優於 O(n log n)

    思路 :
    直覺思路是 , 做一次 hashmap 儲存每一個元素出現個數. 
    接著可以轉為 tuple , ( count , element ) ,  做一次 sorting , 
    最後取前 K 個完成. 
    時間複雜度為 Sorting O(NlogN) , 取前 K 個 O(N) ( Given K <= N ) 
    空間複雜度為 O(N) 
    
    走 Heap 方法 , 那就是優化空間到 Heap 大小為 K .
    但K極端情況下就是能劣化到N. 所以這邊走 Sorting Approach

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        count_map = {}
        for num in nums:
            if num in count_map:count_map[num] += 1 
            else : count_map[num] = 1 
        return  [ e for _ , e in sorted([(count , element) for element,count in count_map.items()] , reverse=True)[:k] ] 
        

