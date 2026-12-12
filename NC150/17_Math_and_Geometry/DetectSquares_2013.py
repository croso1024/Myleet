"""
    題意 :
    平面上的點以資料流 (stream) 的方式陸續加入,設計一個資料結構支援 :
      - 加入一個新點。允許重複點,重複的點視為「不同的點」。
      - 給定一個查詢點,計算有多少種方式可以從資料結構中選出 3 個點,
        與查詢點一起構成一個「正面積」且「邊與 x / y 軸平行 (axis-aligned)」的正方形。

    實作 DetectSquares class :
      - DetectSquares()                    以空的資料結構初始化物件
      - add(point: List[int])              將 point = [x, y] 加入資料結構
      - count(point: List[int]) -> int     回傳以 point = [x, y] 為查詢點時的組合數

    查詢點本身不會被加入資料結構。

    LeetCode 2013 · Medium
    URL : https://leetcode.com/problems/detect-squares/

    Example :
    操作   ["DetectSquares","add",   "add",   "add",  "count",  "count", "add",   "count"]
    參數   [[],             [[3,10]],[[11,2]],[[3,2]],[[11,10]],[[14,8]],[[11,2]],[[11,10]]]
    輸出   [null,           null,    null,    null,   1,        0,       null,    2]

    Constraint :
    point.length == 2
    0 <= x, y <= 1000
    add 與 count 的總呼叫次數最多 3000 次

    思路 :

    複雜度 : Time O(?) / Space O(?)

    Trade-off :

"""

from typing import List


class DetectSquares:

    def __init__(self):
        pass

    def add(self, point: List[int]) -> None:
        pass

    def count(self, point: List[int]) -> int:
        pass


if __name__ == "__main__":

    # Design 類題目:以「操作序列」驅動,格式同 LeetCode 判題輸入
    # (操作名稱 list, 參數 list, 預期輸出 list, 說明) —— None 代表該操作無回傳值
    test_set = [
        (
            ["DetectSquares", "add", "add", "add", "count", "count", "add", "count"],
            [[], [[3, 10]], [[11, 2]], [[3, 2]], [[11, 10]], [[14, 8]], [[11, 2]], [[11, 10]]],
            [None, None, None, None, 1, 0, None, 2],
            "官方範例",
        ),
        (
            ["DetectSquares", "add", "add", "count"],
            [[], [[1, 1]], [[1, 1]], [[1, 1]]],
            [None, None, None, 0],
            "邊界:只有與查詢點重合的點,面積為 0 不算",
        ),
        (
            ["DetectSquares", "add", "add", "add", "add", "add", "count"],
            [[], [[0, 0]], [[0, 0]], [[0, 1]], [[1, 0]], [[1, 0]], [[1, 1]]],
            [None, None, None, None, None, None, 4],
            "重複點視為不同點:2 x 1 x 2 = 4 種組合",
        ),
        (
            ["DetectSquares", "add", "add", "add", "add", "add", "add", "add", "add", "count"],
            [[], [[0, 0]], [[0, 1]], [[1, 0]], [[2, 2]], [[1, 2]], [[2, 1]], [[0, 2]], [[2, 0]], [[1, 1]]],
            [None, None, None, None, None, None, None, None, None, 4],
            "查詢點四個方向各有一個正方形",
        ),
        (
            ["DetectSquares", "add", "add", "add", "count"],
            [[], [[0, 0]], [[0, 2]], [[1, 0]], [[1, 2]]],
            [None, None, None, None, 0],
            "長方形 (1 x 2) 不算正方形",
        ),
        (
            ["DetectSquares", "add", "add", "add", "count", "count", "add", "count"],
            [[], [[0, 0]], [[0, 1]], [[1, 0]], [[1, 1]], [[1, 1]], [[1, 1]], [[0, 0]]],
            [None, None, None, None, 1, 1, None, 1],
            "count 不會把查詢點加入資料結構;之後 add 才會",
        ),
        (
            ["DetectSquares", "add", "add", "add", "count"],
            [[], [[0, 0]], [[0, 1000]], [[1000, 0]], [[1000, 1000]]],
            [None, None, None, None, 1],
            "邊界:座標 0 與 1000",
        ),
    ]

    for ops, args_list, expected_list, note in test_set:
        obj = None
        actual_list = []
        for op, args in zip(ops, args_list):
            if op == "DetectSquares":
                obj = DetectSquares()
                actual_list.append(None)
            else:
                actual_list.append(getattr(obj, op)(*args))

        passed = actual_list == expected_list
        status = "Pass" if passed else "Failed"
        print(f"{status} | {note}")
        print(f"       ops={ops}")
        print(f"       expected={expected_list}")
        print(f"       got     ={actual_list}")
