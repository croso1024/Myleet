"""
    題意 :
    設計一個符合 Least Recently Used (LRU) 淘汰策略的 cache。

    實作 LRUCache class :
      - LRUCache(capacity)   以正整數 capacity 初始化
      - get(key) -> int       key 存在則回傳對應 value,否則回傳 -1
      - put(key, value)       key 已存在則更新 value;否則插入這組 key-value。
                              若插入後 key 數量超過 capacity,淘汰最久沒被使用的 key

    get 與 put 都必須是平均 O(1) 時間複雜度。
    get 命中、以及 put 更新既有 key,都算一次「使用」,會把該 key 變成最近使用。

    LeetCode 146 · Medium
    URL : https://leetcode.com/problems/lru-cache/

    Example :
    操作   ["LRUCache","put","put","get","put","get","put","get","get","get"]
    參數   [[2],       [1,1],[2,2],[1],  [3,3],[2],  [4,4],[1],  [3],  [4]]
    輸出   [null,      null, null, 1,    null, -1,  null, -1,   3,    4]

    Constraint :
    1 <= capacity <= 3000
    0 <= key <= 10^4
    0 <= value <= 10^5
    get 與 put 的總呼叫次數最多 2 * 10^5

    思路 :
    用 HashTable + LinkedList 實作. 
    HashTable 負責 O(1) 的 Get, 回答 Key 是否在 Linked List 內 , 同時要把該Key對應的Node放到 Linked List最前端(最近才用過)
    PUT , 若存在就更新值並把節點放到 Linked List 最前 , 不存在就直接新建推到最前. 


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
from typing import List , Dict 
class ListNode : 

	def __init__(self,key : int ,val : int) : 
		self.key = key 
		self.val = val 
		self.next = None 
		self.prev = None 

class LRUCache:

	def __init__(self, capacity: int):

		# 初始化 Linked List , 並建立 dummy node 
		self.head = ListNode(key=-1 , val=-1) 
		self.tail = ListNode(key=-1 , val=-1) 
		self.head.next = self.tail 
		self.tail.prev = self.head 

		# 內部儲存節點總數 
		self._count = 0 
		self.capacity = capacity
		# 儲存 Key 對應節點 
		self.hashmap : Dict[int , ListNode] = {} 
    
	# 把某個節點拉到最前 , 僅用於 Get / Put 命中舊值
	def _update_to_head(self , node : ListNode): 

		prev = node.prev 
		next = node.next 
		prev.next = next 
		next.prev = prev 
		# 先從該位置移除, 再加回去
		self._count -= 1 
		self._add_new_node(node) 
		

	def _add_new_node(self,node:ListNode) : 

		origin_head = self.head.next 
		self.head.next = node 
		node.prev = self.head 
		node.next = origin_head
		origin_head.prev = node 

		self._count += 1
		if self._count > self.capacity : 
			self._remove_oldest_node() 
			self._count -= 1 

	def _remove_oldest_node(self): 

		origin_tail = self.tail.prev 
		origin_tail_prev = origin_tail.prev  
		origin_tail_prev.next = self.tail 
		self.tail.prev = origin_tail_prev

		remove_key = origin_tail.key 
		del self.hashmap[remove_key]

	def get(self, key: int) -> int:

		if key in self.hashmap : 
			self._update_to_head(self.hashmap[key])
			return self.hashmap[key].val 
		return -1 

	def put(self, key: int, value: int) -> None:

		if key not in self.hashmap : 
			self.hashmap[key] = ListNode( key = key , val = value )
			self._add_new_node(self.hashmap[key]) 

		else : 
			self.hashmap[key].val = value 
			self._update_to_head(self.hashmap[key])
        


# Your LRUCache object will be instantiated and called as such:
capacity = 2 
obj = LRUCache(capacity)
obj.put(1,1)
obj.put(2,2)
print(obj.get(1)) 
obj.put(3,3)
print(obj.get(2)) 