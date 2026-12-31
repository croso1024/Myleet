"""
    題意 :
    給定一個 m x n 的字母盤 board,以及一個單字 word。
    若 word 能由盤面上上下左右相鄰的格子依序拼出來,回傳 True,否則 False。

    同一個格子在一條路徑裡不能重複使用。斜角不相鄰。

    LeetCode 79 · Medium
    URL : https://leetcode.com/problems/word-search/

    Example :
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "ABCCED" -> True
    word = "SEE"    -> True
    word = "ABCB"   -> False

    Constraint :
    m == board.length
    n == board[i].length
    1 <= m, n <= 6
    1 <= word.length <= 15
    board 與 word 只含大小寫英文字母

    思路 :
    這題以規模來看 , 版面大小最大為 6x6 , 字串長度為 15 , 
    如果每一格都暴力展開做一次 DFS , 那時間複雜度是 O( m x n x m x n ) 的量級,在這一題的規模下還是能直接解.
    空間複雜度,要儲存的只有 stack 深度 (字串長度) , 為 O(S) 級別

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""

class Solution:
    # Given len(word) >= 1 
    def exist(self, board: list[list[str]], word: str) -> bool:

        DIRS = [(0,1),(0,-1),(1,0),(-1,0)]
        m , n = len(board) , len(board[0])

        # 從給定位置開始 , 返回以 i,j 起始來走 DFS 是否能湊出 word 
        def _dfs( x,y , index, path:set  ):  
            
            if index == len(word) : return True 

            find = False 

            for dx , dy in DIRS : 

                nx = x + dx 
                ny = y + dy 

                if 0 <= nx < m and 0 <= ny < n and (nx,ny) not in path and board[nx][ny] == word[index] : 
                    path.add((nx,ny))
                    find = find or _dfs(nx,ny , index+1 ,path )
                    path.remove((nx,ny)) 

            return find 

        path = set()

        for i in range(m):
            for j in range(n): 
                if board[i][j] == word[0] : 
                    path.add((i,j))
                    if _dfs(i,j,index=1, path=path) : return True 
                    path.remove((i,j))
        
        return False 