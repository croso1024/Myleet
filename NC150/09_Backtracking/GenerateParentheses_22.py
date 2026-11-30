"""
    題意 :
    給定 n 對括號,產生所有「合法 (well-formed)」的括號組合。

    回傳順序不限。

    LeetCode 22 · Medium
    URL : https://leetcode.com/problems/generate-parentheses/

    Example :
    n = 3 -> ["((()))","(()())","(())()","()(())","()()()"]
    n = 1 -> ["()"]

    Constraint :
    1 <= n <= 8

    思路 :

    直覺上這一題比較直觀 , 走 Backtracking , 控制每一層還能使用的 l / r 數量.
    並保持每一層 l >= r 就會是合法括號. 走到全部用完就能作為解
    每一層可能展開 2 段, 
    故時間複雜度應該是 O(N^2) , 空間上就是疊層 , 最深為 O(N) 


    Trade-off :

"""

from typing import List


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        answers = [] 
        path = [] 

        def _backtracking( l : int , r :int , path : List[str] ): 
            
            if l == 0 and r == 0 : 
                answers.append( "".join(path) )
                return 
            if l == 0 : 
                path.append(")")
                _backtracking(l , r-1 ,path )
                path.pop()
            elif l == r : 
                path.append("(")
                _backtracking(l-1 , r , path) 
                path.pop()
            else : 
                path.append("(")
                _backtracking(l-1 , r , path) 
                path[-1] = ")"
                _backtracking(l , r-1 , path)  
                path.pop()
        
        _backtracking(l = n , r = n , path=path ) 
        return answers



if __name__ == "__main__":
    c = Solution()

    # (n, 預期的完整集合, 說明)
    # 回傳順序不限,比對時一律排序
    full_test_set = [
        (1, ["()"], "官方範例:n = 1"),
        (2, ["(())", "()()"], "n = 2"),
        (3, ["((()))", "(()())", "(())()", "()(())", "()()()"], "官方範例:n = 3"),
        (
            4,
            [
                "(((())))", "((()()))", "((())())", "((()))()", "(()(()))",
                "(()()())", "(()())()", "(())(())", "(())()()", "()((()))",
                "()(()())", "()(())()", "()()(())", "()()()()",
            ],
            "n = 4,共 14 組",
        ),
    ]

    for n, expected, note in full_test_set:
        result = c.generateParenthesis(n)
        passed = result is not None and sorted(result) == sorted(expected)
        status = "Pass" if passed else "Failed"
        print(f"{status} | {note}")
        print(f"       n={n}")
        print(f"       expected={sorted(expected)}")
        print(f"       got     ={sorted(result) if result is not None else None}")

    # (n, 預期組數, 說明)
    # n 較大時只檢查:組數、無重複、每個字串長度皆為 2n
    count_test_set = [
        (5, 42, "n = 5"),
        (6, 132, "n = 6"),
        (7, 429, "n = 7"),
        (8, 1430, "邊界:n = 8"),
    ]

    for n, expected_count, note in count_test_set:
        result = c.generateParenthesis(n)
        if result is None:
            passed = False
            got_count = None
            unique = None
            length_ok = None
        else:
            got_count = len(result)
            unique = len(set(result)) == len(result)
            length_ok = all(len(s) == 2 * n for s in result)
            passed = got_count == expected_count and unique and length_ok
        status = "Pass" if passed else "Failed"
        print(f"{status} | {note}")
        print(f"       n={n}")
        print(f"       expected count={expected_count}")
        print(f"       got      count={got_count}  無重複={unique}  長度皆為 2n={length_ok}")
