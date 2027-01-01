"""
    題意 :
    給定一個 n x n 的 2D 矩陣 matrix,代表一張影像。
    請將影像「順時針旋轉 90 度」。

    必須「原地 (in-place)」修改輸入的矩陣,
    不可以另外配置一個 2D 矩陣來做旋轉。函式不需回傳值。

    LeetCode 48 · Medium
    URL : https://leetcode.com/problems/rotate-image/

    Example :
    matrix = [[1,2,3],[4,5,6],[7,8,9]]
        -> [[7,4,1],[8,5,2],[9,6,3]]
    matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
        -> [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]

    Constraint :
    n == matrix.length == matrix[i].length
    1 <= n <= 20
    -1000 <= matrix[i][j] <= 1000

    思路 :
    直覺上這一題 , 我記得有一個簡單的矩陣旋轉做法,在紙筆上推演. 
    a1 a2 a3 
    b1 b2 b3 
    c1 c2 c3 
    要順時針轉90度變為 : 
    c1 b1 a1 
    c2 b2 a2 
    c3 b3 a3 
    我印象中的操作是做 row / column 級別的對調 , 然後還有對角線的對調. 這樣組合加上考慮先後順序有2 x 2 x 2 = 8 種, 在文字上推演看看
    想一下看起來做 row 級別的對調 , 然後沿著右上到左下的對角線對調一次就能完成. 
    但也可以先做另一條對角線的對調再做 row 級對調都可以

    複雜度 : 
    時間複雜度 , 就是操作盤面 O(N^2) 級別 , 空間上只需要 O(1) 額外儲存空間

    複習評語 :
    需要想一下旋轉矩陣的做法 , 但想到後實作簡單
"""
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix) 
        # 先做沿著左上到右下的對角線對調 , 再做 row 對調. 
        for i in range(n):
            for j in range(i+1,n): 
                matrix[i][j] , matrix[j][i] = matrix[j][i] , matrix[i][j] 
        # 對每一條row做對調 
        for i in range(n): 
            for j in range(n//2): 
                matrix[i][j] , matrix[i][n-j-1] = matrix[i][n-j-1] , matrix[i][j]
        return None 
                
                

        