"""
    題意 :
    給定一個 m x n 的棋盤 board。格子是 'X' 或 'O'。
    把被 'X' 上下左右圍住的區域裡,所有 'O' 改成 'X'。

    有任何一格貼著棋盤邊界的區域不算被圍住,那些 'O' 留著。
    斜角不算相連。

    直接改 board,不要回傳新的棋盤。

    LeetCode 130 · Medium
    URL : https://leetcode.com/problems/surrounded-regions/

    Example :
    board = [
      ["X","X","X","X"],
      ["X","O","O","X"],
      ["X","X","O","X"],
      ["X","O","X","X"],
    ] -> [
      ["X","X","X","X"],
      ["X","X","X","X"],
      ["X","X","X","X"],
      ["X","O","X","X"],
    ]
    board = [["X"]] -> [["X"]]

    Constraint :
    m == board.length
    n == board[i].length
    1 <= m, n <= 200
    board[i][j] 是 'X' 或 'O'

    思路 :
    這一題要把所有沒有聯通到外部的 "O" 群翻轉為 "X" , 
    只有能連通到外部的可以留下.

    最直接的想法是針對邊緣的"O"做一次 DFS/BFS 展開,先確認哪些 "O" 是可以連通到外部的.
    接著把所有不在可聯通集合的"O"改為 "X" , 
    這樣時間複雜度本身是 O( m x n ) , 空間也是 O(m x n)

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
from typing import List , Tuple  , Set 
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m , n = len(board) , len(board[0])
        
        stack = [] 
        for i in range(m) : 

          if board[i][0] == "O" : 
            board[i][0] = "#" 
            stack.append((i,0)) 

          if board[i][n-1] == "O": 
            board[i][n-1] = "#" 
            stack.append((i,n-1)) 

        for j in range(n): 
          if board[0][j] == "O" : 
            board[0][j] = "#" 
            stack.append((0,j)) 
          
          if board[m-1][j] == "O": 
            board[m-1][j] = "#"
            stack.append((m-1,j))

        # 把邊緣都加入 stack , 開始走 DFS 

        DIRS = [(0,1),(0,-1),(1,0),(-1,0)]
        while stack : 
          
          x , y = stack.pop() 

          for dx , dy in DIRS : 
            nx , ny = x + dx , y + dy 
            if 0<=nx<m and 0<=ny<n and board[nx][ny] == "O" : 
              board[nx][ny] = "#" 
              stack.append((nx,ny)) 

        # 全部走完之後 , 雙 loop 掃過一次把 "#" 變成 "O" , "O" 變成 "X" 
        for i in range(m):
          for j in range(n):

            if board[i][j] == "#" : board[i][j] = "O"
            elif board[i][j] == "O" : board[i][j] = "X"
        return board 

        