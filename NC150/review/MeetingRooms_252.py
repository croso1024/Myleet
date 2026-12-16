"""
    題意 :
    給定若干會議的時間區間 intervals,其中 intervals[i] = [starti, endi]。
    判斷一個人是否能「參加所有會議」,可以則回傳 True,否則回傳 False。

    兩場會議的時間若有重疊就無法同時參加。
    結束時刻與下一場的開始時刻相同,不算重疊。
    intervals 為空時,回傳 True。

    LeetCode 252 · Easy
    URL : https://leetcode.com/problems/meeting-rooms/
    ※ 此題在 LeetCode 為 Premium 鎖定題。
      題意採用 NeetCode 的通用敘述。
    免費可練 : https://neetcode.io/problems/meeting-schedule

    Example :
    intervals = [[0,30],[5,10],[15,20]] -> False
    intervals = [[7,10],[2,4]]          -> True

    Constraint :
    0 <= intervals.length <= 10^4
    intervals[i].length == 2
    0 <= starti < endi <= 10^6

    思路 :
    判斷一個人是否能參加所有會議. 需要檢查是否有任何區間是 overlap 的. 只要沒有任何 overlap 就代表可以.
    先做 Sorting , 依據會議起始時間. 如果要求完全沒有任何 overlap 則按照以下 : 

    已知 Sorting 完成後 , sorted_intervals[i].start <= sorted_intervals[i+1].start
    只要 sorted_intervals[i].end >= sorted_intervals[i+1].start 則必然重疊. 

    複雜度 :
    時間複雜度開銷主要在排序 , 需要 O(NlogN) , 直接用題目給的原始陣列去修改. 

    複習評語 :
"""
# Definition of Interval:
from typing import List 
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        
        sorted_intervals = sorted(intervals , key = lambda interval : interval.start ) # 只用 start 去排序. 

        cur_end = None 
        for interval in sorted_intervals : 
            start = interval.start 
            end = interval.end 
            if cur_end is None : 
                cur_end = end 
                continue 
            
            if cur_end > start : 
                return False  
            else : 
                cur_end = end 
        
        return True 


