"""
    題意 :
    給定一個由互異整數組成的陣列 nums,回傳它的所有排列。

    排列之間的順序不限。排列內部的元素順序有意義,
    [1,2,3] 與 [1,3,2] 是不同的排列。

    LeetCode 46 · Medium
    URL : https://leetcode.com/problems/permutations/

    Example :
    nums = [1,2,3] -> [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
    nums = [0,1]   -> [[0,1],[1,0]]
    nums = [1]     -> [[1]]

    Constraint :
    1 <= nums.length <= 6
    -10 <= nums[i] <= 10
    nums 中的元素互異

    思路 :
    回傳所有可能的排列 , 這一題就是按照 Backtracking , 而且不做剪枝.
    所有排列是連順序變化都視為不同. 因此時間複雜度本身是階層. Backtracking 的過程中,維護當前的 Permutation Path 的空間複雜度應該是 O(N) , 因為遞迴深度本身也只到N , Path 長度也到 N 

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
from typing import List 

class Solution:

    def permute(self, nums: list[int]) -> list[list[int]]:

        size = len(nums)
        results = [] 
        
        # 用一個 bit array 表示目前哪一個數字還能使用
        available = [1 for i in range(size)] 

        # 函數記錄當前 Permutation , 遞迴的當下還有哪些數字可用則依照 availble 的 bit array 來確認
        def _backtracking( permutation : List[int] ) : 

            if len(permutation) == size : 
                results.append(permutation[:]) 
                return 
            
            # 如果還沒到達,代表還要往下展開.
            # 只能展開還沒使用過的

            for i in range(size): 

                if available[i] :  

                    available[i] = 0 
                    permutation.append(nums[i])
                    _backtracking(permutation)
                    permutation.pop() 
                    available[i] = 1 
        
        permutation = [] 
        _backtracking(permutation=permutation)
        
        return results 

s = Solution()
r = s.permute([ 1,2,3 ]) 
print(r)


