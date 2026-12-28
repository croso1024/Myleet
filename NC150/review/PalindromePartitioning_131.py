"""
    題意 :
    給定一個字串 s,把它切成若干段,使每一段都是迴文。
    回傳所有這樣的切法。

    每一種切法裡,片段的順序就是它們在原字串裡的順序。
    切法之間的順序不限。

    LeetCode 131 · Medium
    URL : https://leetcode.com/problems/palindrome-partitioning/

    Example :
    s = "aab" -> [["a","a","b"],["aa","b"]]
    s = "a"   -> [["a"]]

    Constraint :
    1 <= s.length <= 16
    s 只含小寫英文字母

    思路 :
    這一題走 Backtracking , 思路比較特殊.
    我也回頭翻了過往的筆記 , 得到採用 Backtracking , 每一步要切多長的刀這個靈感. 

    時間複雜度 : 
    考慮到總時間為有多少展開節點 , 以及每一個節點的工作量;
    節點工作量主要是數回文 , 複製字串 , append / pop, 故為 O(S) 
    總結點數要砍能切出多少分枝 , S個字母有 s-1 個縫隙,每個縫隙可切可不切故有 2^S 節點 , 
    總時間複雜度為 O( S x 2^S ) , 空間的部分 , 不考慮輔助空間的情況下,遞迴深度最大為S , Path最多也是 S , 因此不考慮輔助空間的情況下空間複雜度為 O(S) , 
    但考慮輔助空間 ( 解空間 ) , 那會飆回 O(2^S)


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
from typing import List 
class Solution:

    def partition(self, s: str) -> list[list[str]]:

        size = len(s)
        results = [] 

        def _is_palindrome( s:str ) -> bool:
            i = 0 
            length = len(s)
            while i < length // 2 : 
                if s[i] == s[length-1-i] :
                    i += 1 
                else : return False 
            return True 

        # i : 當前要從哪個 index 開始
        def _backtracking( i , path : List[str]  ) : 
            # 判斷 path 最後一個值是否是回文 , 如果不是回文就直接砍枝
            if path and not _is_palindrome(path[-1]) : return 

            if i == size : 
                results.append( path[:] ) 
                return 

            # 看還可以切成幾個步長
            for step in range( 1, size-i+1  ) : 
                path.append( s[i:i+step] )
                _backtracking( i + step , path )
                path.pop() 
        
        path=[]
        _backtracking(0 ,path)
        return results 

s = Solution()
print(s.partition( "aab" ))
print(s.partition( "a" ))