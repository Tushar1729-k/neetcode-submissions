import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
  def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    min_heap = []
    # push the head of each list into the heap
    for i in range(len(lists)):
      if lists[i]:
        heapq.heappush(min_heap, (lists[i].val, i, lists[i]))
    
    result_head = None
    result_ptr = None
    idx = 0
    while min_heap:
      min_tuple = heapq.heappop(min_heap)
      min_node = min_tuple[2]
      min_val = min_tuple[0]
      if min_node.next:
        heapq.heappush(min_heap, (min_node.next.val, idx, min_node.next))
      if not result_ptr:
        result_head = ListNode(min_val)
        result_ptr = result_head
      else:
        result_ptr.next = ListNode(min_val)
        result_ptr = result_ptr.next
      idx += 1
    
    return result_head