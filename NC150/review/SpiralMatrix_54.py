"""
    題意 :
    給定一個 m x n 的整數矩陣 matrix,
    請依照「順時針螺旋順序 (spiral order)」回傳矩陣中的所有元素。

    LeetCode 54 · Medium
    URL : https://leetcode.com/problems/spiral-matrix/

    Example :
    matrix = [[1,2,3],[4,5,6],[7,8,9]]             -> [1,2,3,6,9,8,7,4,5]
    matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]    -> [1,2,3,4,8,12,11,10,9,5,6,7]

    Constraint :
    m == matrix.length
    n == matrix[i].length
    1 <= m, n <= 10
    -100 <= matrix[i][j] <= 100

    思路 :
    這一題的標準做法 , 應該是去記錄當前還可以被走訪的邊界 , 然後再走訪過程中踩在邊界內. 

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        
        m , n = len(matrix) , len(matrix[0]) 

        results = [] 

        # 邊界 : 用來限制還能走的格子
        top , bottom = 0 , m - 1 
        left , right = 0 , n - 1 

        while bottom >= top and right >= left : 


            # 走上方的左到右
            for y in range(left , right + 1 ) : 
                results.append(matrix[top][y]) 
            top += 1 

            # 走右側的上到下 
            for x in range(top , bottom + 1 ) : 
                results.append(matrix[x][right]) 
            right -= 1 
            
            # 走底部的右到左. 要先做一次確認避免剛才改為Top之後其實 top 已經蓋過去
            if bottom >= top : 
                for y in range(right , left - 1 , -1 ):
                    results.append(matrix[bottom][y]) 
                bottom -= 1 

            if right >= left : 
                for x in range(bottom , top - 1 , -1 ) : 
                    results.append(matrix[x][left])
                left += 1 
        
        return results

       
            
# TEST CASE1 : [[1,2,3],[4,5,6],[7,8,9]]
# TEST CASE2 : [[1,2,3,4],[5,6,7,8],[9,10,11,12]]