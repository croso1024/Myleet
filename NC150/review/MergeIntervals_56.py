"""
    題意 :
    給定若干區間 intervals,其中 intervals[i] = [starti, endi]。
    把所有重疊的區間合併,回傳合併後的區間。
    合併後的區間彼此不重疊,而且要蓋住原本的每一段。

    兩段只要有交集就算重疊,端點相接也算。
    例如 [1,4] 與 [4,5] 要合成 [1,5]。
    區間之間的順序不限,區間內部維持 [start, end]。

    LeetCode 56 · Medium
    URL : https://leetcode.com/problems/merge-intervals/

    Example :
    intervals = [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
    intervals = [[1,4],[4,5]]                 -> [[1,5]]

    Constraint :
    1 <= intervals.length <= 10^4
    intervals[i].length == 2
    0 <= starti <= endi <= 10^4

    思路 :
    直覺看上去會覺得就是先進行排序後線性走訪. 
    並持續把可合併的納入,遇到不可合併的就把當前手上這塊丟回結果集. 
    最後走完記得把手上的也丟回結果集就好.

    時間複雜度 O(NlogN ) , 主要是做 sorting 
    空間複雜度 , O(N) 儲存解答 , 否則只用 O(1) , sorting 是 in-place 處理 

    複習評語 : 這一題算是簡單的 Interval 類型,蠻直覺得. 時間與空間複雜度的計算也單純
"""
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        # 先做 sorting , Given intervalk[i] = (ai,bi) , ai <= bi 
        intervals.sort() 

        cur_interval  = intervals[0]
        results = [] 

        for i in range(1 , len(intervals)) : 

            # 檢查當前走訪的這塊與目前手上的這塊是否有交集. 
            next_interval = intervals[i] 

            # 下一塊的起始點早於當前這塊的終點 , 就要合併
            if next_interval[0] <= cur_interval[1] : 
                # 合併並擴展 , 由於我們 sort 過 , 因此在左邊界上,新的interval不可能大於cur , 只要比舊的 
                cur_interval[1] = max(cur_interval[1] , next_interval[1])
            else : 
                results.append(cur_interval)
                cur_interval = next_interval

        # 走完之後,需要把手上的 interval 放進去 
        results.append(cur_interval)

        return results



        
