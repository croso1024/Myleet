"""
    題意 :
    給定一個 m x n 的二進位網格 grid。
    一座島由上下左右相鄰的 1(陸地)連成。斜對角不算相鄰。
    網格四邊的外側都視為水。

    島的面積是這座島上 1 的格子數。
    回傳最大的島面積。沒有島就回傳 0。

    LeetCode 695 · Medium
    URL : https://leetcode.com/problems/max-area-of-island/

    Example :
    grid = [
      [0,0,1,0,0,0,0,1,0,0,0,0,0],
      [0,0,0,0,0,0,0,1,1,1,0,0,0],
      [0,1,1,0,1,0,0,0,0,0,0,0,0],
      [0,1,0,0,1,1,0,0,1,0,1,0,0],
      [0,1,0,0,1,1,0,0,1,1,1,0,0],
      [0,0,0,0,0,0,0,0,0,0,1,0,0],
      [0,0,0,0,0,0,0,1,1,1,0,0,0],
      [0,0,0,0,0,0,0,1,1,0,0,0,0],
    ] -> 6
    grid = [[0,0,0,0,0,0,0,0]] -> 0

    Constraint :
    m == grid.length
    n == grid[i].length
    1 <= m, n <= 50
    grid[i][j] 是 0 或 1

    思路 :
    這一題看起來走DFS , BFS都可以. 
    就是每次遇到島就展開 , 同時記錄一輪展開內該島的最大值來與全域最大值做比較. 
    我這邊選擇做 DFS , 用 Stack 處理展開. 


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""


class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        
        m , n = len(grid) , len(grid[0])

        # 已知如果沒有島就至少回 0 
        maximum_area = 0
        
        # 這一題不使用 visited set , 直接把踩過的地板更新成 0 
        
        
        DIRS = [(1,0) , (-1,0) , (0,1) , (0,-1)]
        # 遇到島時 , dfs 展開,紀錄此島大小. 吐回島的大小
        def _dfs( i : int , j : int ) -> int : 
            
            island_area = 0 
            stack = [(i,j)] 
            grid[i][j] = 0 
            while stack : 
                
                x,y = stack.pop()  
                island_area += 1 

                # 檢查周圍是否有其他陸地
                for dx , dy in DIRS : 
                    
                    nx , ny = x + dx , y + dy

                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1 : 
                        stack.append((nx,ny))
                        grid[nx][ny] = 0 
            
            return island_area

        for i in range(m):
            for j in range(n): 
                
                # 碰到陸地,就丟進 dfs 算一下,並更新解. 相鄰的整塊地就會被變成0 , 不會再採到
                if grid[i][j] == 1 : 
                  island_area_size = _dfs(i,j) 
                  maximum_area = max(maximum_area , island_area_size)

        return maximum_area 
                


        

        