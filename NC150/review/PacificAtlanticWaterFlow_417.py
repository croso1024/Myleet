"""
    題意 :
    有一座 m x n 的島。左邊與上邊緊鄰太平洋,右邊與下邊緊鄰大西洋。
    heights[r][c] 是格子 (r, c) 的高度。

    雨水只能往上下左右流,而且只能流進高度小於或等於自己的鄰居。
    靠海的格子可以直接把水送進那一邊的海。

    回傳所有雨水能同時流到兩片海的座標 [r, c]。
    回傳順序不限。

    LeetCode 417 · Medium
    URL : https://leetcode.com/problems/pacific-atlantic-water-flow/

    Example :
    heights = [
      [1,2,2,3,5],
      [3,2,3,4,4],
      [2,4,5,3,1],
      [6,7,1,4,5],
      [5,1,1,2,4],
    ] -> [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
    heights = [[1]] -> [[0,0]]

    Constraint :
    m == heights.length
    n == heights[r].length
    1 <= m, n <= 200
    0 <= heights[r][c] <= 10^5

    思路 :

    哪些格子的雨水可以同時流到兩片海洋!? ,  
    某一個格子可以留到兩片海洋, 不代表路徑上的就可以. 水只能往等高或更低的方向去. 

    目標是在時間複雜度 O( m x n ) 的情況下 , 就得到結果. 
    先令 m x n = N , 方便註記複雜度

    只要算出能流到大西洋的格子 , 再算出能流到太平洋的. 取交集就是答案.
    而算出能流到XX洋的格子 , 只需要 O(N) 時間複雜度. 空間上也為 O(N) 


    複習評語 : 這一題思路不難 , 但我自己沒有想到除了我的解法以外的解法. 另外這一題細節也不算難. 只有要寫得程式碼量多一點而已. 
"""

from typing import List , Set ,Tuple
class Solution:
	def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:

		m , n = len(heights) , len(heights[0])
        
        # 定義一個輔助函數 , 用來算哪些格子可以流到太平洋或大西洋. 
        # 按照水流規則 , 從 init_cells 逆推 , 返回從初始格子可以到達的所有格子
		def _find_reachable_cells( init_cells : List[List[int]]) -> Set[Tuple[int]] : 
            
			DIR = [(0,1) , (0,-1) , (1,0) , (-1,0)]
			stack = [] 
			visited = set()
            # 走 DFS 就好. 
			for cell in init_cells : 
				element = (cell[0],cell[1])
				stack.append(element) 
				visited.add(element)

			# 開始探索
			while stack : 

				cell = stack.pop() 
				x , y = cell[0] , cell[1]

				for dx , dy in DIR : 

					nx , ny = x + dx , y + dy 

					# 只要 nx , ny 沒有超出棋盤. 然後還沒走過 , 且符合水流規則就可以走 ( 這邊是逆推 , 所以下一格高度要 >= 當前格 )
					if 0 <= nx < m and 0 <= ny < n and (nx,ny) not in visited and heights[nx][ny] >= heights[x][y] : 
						stack.append((nx,ny))
						visited.add((nx,ny))

			# DFS 完成之後,就是從 init_cells 可以到達的所有位置
			return visited

		# 接著算出從大西洋可以到哪 , 從太平洋可以到哪 , 再取交集就結束. 
		init_pacific = [ (0 , i ) for i in range(n) ] + [ (i , 0 ) for i in range(m) ]  # 有重複部分沒差, DFS Visited 會吃掉
		init_atlantic = [ ( m-1 , i ) for i in range(n) ] +  [ ( i , n-1 ) for i in range(m) ] 
		
		return  list(  _find_reachable_cells(init_pacific) & _find_reachable_cells(init_atlantic)  )  
          

