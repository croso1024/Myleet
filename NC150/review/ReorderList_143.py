"""
    題意 :
    給定單向鏈結串列的頭節點 head,將節點依「頭、尾、次頭、次尾 …」交錯重排。
    必須原地修改,不可回傳新串列。

    以 n 個節點 L0 → L1 → … → Ln-1 為例,重排後應為:
    L0 → Ln-1 → L1 → Ln-2 → L2 → …

    LeetCode 143 · Medium
    URL : https://leetcode.com/problems/reorder-list/

    Example :
    head = [1,2,3,4]   -> [1,4,2,3]
    head = [1,2,3,4,5] -> [1,5,2,4,3]

    Constraint :
    節點數量範圍為 [1, 5 * 10^4]
    1 <= Node.val <= 1000

    思路 :

    最直覺的解法就是先走訪一次用一個 Array 記錄下來每一個節點. 
    0,1,2,3,4,5 
    需要被縫合成 0 , 1 , 2 , 4 , 5  基本上就是兩個指標按順序內縮,串聯所有節點. 
    這樣一來時間複雜度為 O(N) , 空間複雜度為O(N) , 作為我們的第一個解
    

    複雜度 : Time O(?) / Space O(?)

    複習評語 : 很快就能想出雙 O(N) 的解法,沒有仔細去細想更加的優化. 但我覺得空間上應該很難優化.而時間上最多也必然是O(N)
"""

from typing import Optional , List , Dict 

class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

        reference_array : List[ListNode] = [] 

        probe = head 
        while probe is not None : 
            reference_array.append(probe) 
            probe = probe.next 

        # 完成後開始準備串接
        dummy_head = ListNode()
        probe = dummy_head
        l , r = 0 , len(reference_array) - 1 

        while l <= r : 

            probe.next = reference_array[l] 
            probe = probe.next 
            l += 1 

            if l < r : 
                probe.next = reference_array[r] 
                probe = probe.next 
                r -= 1 

            probe.next = None         
        return dummy_head.next 

            

