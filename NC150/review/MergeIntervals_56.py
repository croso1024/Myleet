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

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        