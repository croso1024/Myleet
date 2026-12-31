"""
    題意 :
    總共有 numCourses 門課,編號從 0 到 numCourses - 1。
    prerequisites[i] = [ai, bi] 表示要先修完 bi,才能修 ai。

    回傳一種可以把所有課修完的順序。
    有多種合法順序時,回傳任何一種都可以。
    若不可能修完所有課,回傳空 list。

    LeetCode 210 · Medium
    URL : https://leetcode.com/problems/course-schedule-ii/

    Example :
    numCourses = 2, prerequisites = [[1,0]]                 -> [0,1]
    numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]] -> [0,1,2,3]
    numCourses = 1, prerequisites = []                      -> [0]

    Constraint :
    1 <= numCourses <= 2000
    0 <= prerequisites.length <= numCourses * (numCourses - 1)
    prerequisites[i].length == 2
    0 <= ai, bi < numCourses
    ai != bi
    每一對先修關係都不重複

    思路 :
    走 BFS, 同時計算每一門課的 indegree 來決定是否可以解鎖,加入BFS Queue 即可. 
    預期建立圖本身需要走 O(E) 時間複雜度 , 儲存成本就是 O(V+E) 
    BFS 過程中 , 每一個節點需要檢查所屬Edge並更新對向節點的 indegree , 操作數仍然在 O(E) 

    所以時間複雜度本身應該是 O(E) , 儲存成本則為 O(V+E)


    複習評語 :
"""

from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        
        graph = { i:set() for i in range(numCourses) }  
        indegree = { i : 0 for i in range(numCourses)}

        # 先修 bi 才能去 ai , 順便記錄每一堂課有多少個先修
        for ai , bi in prerequisites : 
            graph[bi].add(ai) 
            indegree[ai] += 1 

        # 全部完成之後準備 BFS 
        queue = deque([ course for course,indegree_count in indegree.items() if indegree_count == 0 ])
        take_course_path = []

        while queue : 

            course = queue.popleft() 
            take_course_path.append(course)

            # 檢查這堂課程可以解鎖哪些課程 : 
            for next_course in graph[course] : 

                indegree[next_course] -= 1 
                # indegree 計數器本身取代 visited , 確保課程只會丟進queue一次
                if indegree[next_course] == 0 :
                    queue.append(next_course)

        return take_course_path if len(take_course_path) == numCourses else [] 
