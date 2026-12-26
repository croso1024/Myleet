f"""
    題意 :
    給定一個整數陣列 nums 與一個整數 k,
    回傳「總和等於 k 的子陣列」共有幾個。
    子陣列是陣列中一段連續且非空的元素。

    LeetCode 560 · Medium
    URL : https://leetcode.com/problems/subarray-sum-equals-k/

    Example :
    nums = [1,1,1], k = 2 -> 2
    nums = [1,2,3], k = 3 -> 2

    Constraint :
    1 <= nums.length <= 2 * 10^4
    -1000 <= nums[i] <= 1000
    -10^7 <= k <= 10^7

    思路 :
    這一題用固定窗口去掃 , 會是時間複雜度 O(N^2) ,
    仔細觀察題目給定的值,如果用 a_i 表示從 nums[0] 累積到 nums[i] 的值. 
    那麼任意一個子陣列都可以表達為 a_i - a_j , 例如完整子陣列和為  a_n , 
    那總和等於 k 的子陣列有幾個這件事 , 應該可以用 hashmap 結合 prefix sum 來處理.

    e.g.
    a0 , a1 , a2 , a3 , ... , ak  , ak 代表累積到第k個值的總和
    假設要找某個子陣列總和為k , 相當於找  ak - aw (k > w > 0) = k 
    換算一下 :  ak - k = aw , 因此只要找當前累積值是否在 hashmap 內,並一路追蹤特定值在目前為止的累積值中出現過幾次.
    另外初始化 Case 為 0 出現 1 次 


    以題目給的 [1,1,1] , k = 2 來說, 
    在走訪過程中 : 
    a_0 = 1  , 此時 hashmap累積值為0的有一個 (初始化的) ,  1-2=-1 不在 hashmap , 之後寫入 hashmap內累積值為1的有1個
    a_1 = 2  , 此時 2-2 在 hashmap , 有1個 , 因此答案 +1 , 之後 hashmap 累積值為 2 的有 1 個
    a_2 = 3  , 3-2 在 hashmap , 答案 + 1 

    更複雜的 Case: 
    [1,-1,2,-1,3] , 找 1 

    a0 = 1 , 此時 a0 - 1 = 0 , map [ 0:1 ] , 解答 +1 , 把累積值 1 寫入map
    a1 = 0 , 此時 map [ 0:1 , 1:1 ] ,  0 - 1 = -1 , 不在map , 把累積值0寫入 map 
    a2 = 2 , 此時 map [0:2 ,1:1] , 2-1=1 , 在map解答+1 把累積值2寫入 map 
    a3 = 1 , 此時 map [0:2,1:1,2:1] , 1-1=0 , 在解答有兩組 +2 , 把累積值1 寫入map



    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
from typing import List 
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        answer = 0 
        prefix_sum = 0 
        hashmap = {0:1} 

        for num in nums : 

            prefix_sum += num 

            # prefix_sum = ak 

            target = prefix_sum - k 
            if target in hashmap : answer += hashmap[target]

            if prefix_sum in hashmap : hashmap[prefix_sum] += 1 
            else : hashmap[prefix_sum] = 1 

        return answer 

s = Solution() 

test_case = [
    ([1,1,1] , 2),
    ([1,2,3] , 2),
    ([1,-1,2,1,3],1),
]
for t , k  in test_case : 
    print(s.subarraySum(t, k ) )