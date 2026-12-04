"""
    題意 :
    給定單向鏈結串列的頭節點 head,將整個串列反轉,並回傳反轉後的頭節點。

    LeetCode 206 · Easy
    URL : https://leetcode.com/problems/reverse-linked-list/

    Example :
    head = [1,2,3,4,5] -> [5,4,3,2,1]
    head = [1,2]       -> [2,1]
    head = []          -> []

    Constraint :
    串列中節點數量範圍為 [0, 5000]
    -5000 <= Node.val <= 5000

    思路 :

    走遞迴 , 遞迴定義為反轉整個 Linked list , 並返回新的  Head. 

    node1 -> node2 -> node3 

    反轉流程就是先將 cur.next 對應到的節點存個 ref , 再對 cur.next 呼叫反轉. 
    遞迴底層一路把最尾的節點傳上來.

    時間複雜度 O(N) , 空間複雜度等於遞迴堆疊O(N) , 但這一題走 while loop 處理就是 O(C) 空間 


    複習評語 : 這一題遞迴版很直覺 , 但迴圈版有多一些細節要處理
"""
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Solution 1 : recursive 
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        if head is None : return 
        elif head.next is None : return head 
        ref : ListNode = head.next 
        last = self.reverseList(ref) 
        head.next = None 
        ref.next = head 
        return last 

# Solution 2 : while-loop 

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        
        prev = None 
        cur = head 

        # 用來勾住尾巴.
        hook = None 

        while cur and hook is None  : 

            if cur.next is None : 
                hook = cur 
                next = None 
            else : 
                next = cur.next 

            cur.next = prev 
            prev = cur 
            if next :  cur = next 
        
        return hook 

        