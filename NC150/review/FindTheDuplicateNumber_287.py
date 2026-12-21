"""
    題意 :
    給定一個整數陣列 nums,其中包含 n + 1 個整數,每個整數都落在 [1, n]。
    陣列裡只有一個數字會重複出現(至少兩次),其餘數字最多出現一次。
    回傳這個重複的數字。

    不得修改 nums,且只能使用常數額外空間。

    LeetCode 287 · Medium
    URL : https://leetcode.com/problems/find-the-duplicate-number/

    Example :
    nums = [1,3,4,2,2] -> 2
    nums = [3,1,3,4,2] -> 3
    nums = [3,3,3,3,3] -> 3

    Constraint :
    1 <= n <= 10^5
    nums.length == n + 1
    1 <= nums[i] <= n
    nums 中除了恰好一個數字會出現兩次以上,其餘數字都只出現一次

    思路 : 
    Naive 解法就是 Hashmap , 加上線性掃描 , 這樣會得到雙 O(N) 的解法. 
    另一個 Naive 解法是 Sorting , 變成時間 O(NlogN), 空間 O(C)  
    而現在這一題要求不動到原始Array , 而且只能用常數空間,看起來應該是要求 O(N)時間 + O(C) 空間.

    題目給定 N+1 個數字 , 因此 Array 有效 Index 為 0 ~ N , 而已知給定的數字為 1,N 
    因此可以從編號 Index 0 出發 , 內部每一個數字都不會 Index out of range. 
    每一個數字應該都可以連接到另一個數字. 一旦出現環,就表示有某個數字重複出現了. 
    而環的起點就是重複的數字. 

    用快慢指標來找環的起點. 演算法上是走快慢標.
    先走到快慢標相遇,相遇代表已經在環內了,然後再讓兩個標以相同速度走到相遇就會是環的起點

    A - B - C 
           / \ 
          D   E
           \ /
            F

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        
        slow , fast = nums[0] , nums[nums[0]]

        while slow != fast : 
            slow = nums[slow] 
            fast = nums[nums[fast]]
        
        # 一旦遇到了,就重置一個,開始和慢指標都一次一步.
        probe = 0
        print(f"Find at {probe} / Slow : {slow}")
        
        while probe != slow : 
            slow = nums[slow]
            probe = nums[probe]
            

        # 再次命中後指向的數值就是解答 
        return probe


case = [3,1,3,4,2]
s = Solution()
print(s.findDuplicate(case) ) 


            
        