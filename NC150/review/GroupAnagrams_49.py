"""
    Group Anagrams · LeetCode 49 · 🟨 Med
    URL : https://leetcode.com/problems/group-anagrams/

    題意 :
    給定一個字串陣列 strs，請將所有互為變位詞（anagram，字母組成相同、順序不同）的字串
    分到同一組，回傳所有分組。分組之間的順序、以及同一組內字串的順序都不限定。

    Constraint :
    1 <= strs.length <= 10^4
    0 <= strs[i].length <= 100
    strs[i] 僅由小寫英文字母組成

    思路 : 如果直接 sorting 所有的字. 之後走 hash map 去存是否是一種方案!? 
    => 是 , Sorting 所有的字需要  O(N * SlogS) , 之後實際儲存就是 O(N) 

    複習評語 : 這一題的解法蠻單純的,只是還是會去思考有沒有時間更好的解. 
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        # Dict[str , List[str]] 
        grouping = {} 

        for s in strs : 

            # 先做 sorted , 並作為 Key , 檢查一下是不是可以放.
            key = "".join(sorted(s))

            if key in grouping : 
                grouping[key].append(s) 
            else : 
                grouping[key] = [s] 
        
        # wrap up all group 
        return [ g for g in grouping.values()]

            


