"""
    題意 :
    給定單向鏈結串列的頭節點 head,判斷串列中是否存在環(cycle)。
    若某個節點可經由持續跟隨 next 指標再次回到自己,則視為有環。

    LeetCode 141 · Easy
    URL : https://leetcode.com/problems/linked-list-cycle/

    Example :
    head = [3,2,0,-4], pos = 1  -> True
    head = [1,2],      pos = 0  -> True
    head = [1],        pos = -1 -> False

    Constraint :
    節點數量範圍為 [0, 10^4]
    -10^5 <= Node.val <= 10^5
    pos 為 -1,或是串列中某個合法 index(0-based)
    題目保證 pos 若不是 -1,則 tail.next 會指回該 index 的節點

    思路 :
    偵測某個 Linked list 是否包含迴圈. 
    走快慢指標的方案處理. 
    時間複雜度為 O(N) , 空間為 O(1)
    複習評語 :
"""
# Definition for singly-linked list.

from typing import Optional
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:

    def hasCycle(self, head: Optional[ListNode]) -> bool:

        slow , fast = head , head 

        while fast.next is not None and fast.next.next is not None  : 
            
            slow = slow.next 
            fast = fast.next.next 

            if slow == fast : return True 

        # 如果 fast 還走的到,就能繼續走.走不到代表沒有cycle
        return False 

        