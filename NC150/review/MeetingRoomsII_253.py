"""
    題意 :
    給定若干會議的時間區間 intervals,其中 intervals[i] = [starti, endi]。
    回傳要讓所有會議都能召開,最少需要幾間會議室。

    一場會議的結束時間到了,那間會議室就可以給下一場用。
    結束時刻與下一場的開始時刻相同,算同一間可以接上,不需要多開一間。

    LeetCode 253 · Medium
    URL : https://leetcode.com/problems/meeting-rooms-ii/
    ※ 此題在 LeetCode 為 Premium 鎖定題。
      題意採用 NeetCode 的通用敘述。
    免費可練 : https://neetcode.io/problems/meeting-schedule-ii

    Example :
    intervals = [[0,30],[5,10],[15,20]] -> 2
    intervals = [[7,10],[2,4]]          -> 1

    Constraint :
    1 <= intervals.length <= 10^4
    0 <= starti < endi <= 10^6

    思路 :

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
