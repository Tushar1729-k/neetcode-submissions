class ListNode:
  def __init__(self, val=0, next=None):
    self.val = val
    self.next = next 

class MyLinkedList:

  def __init__(self):
    self.head = None

  def get(self, index: int) -> int:
    list_ptr = self.head
    while list_ptr is not None and index != 0:
      list_ptr = list_ptr.next
      index -= 1

    if list_ptr is None or index != 0 :
      return -1
    else:
      return list_ptr.val

  def addAtHead(self, val: int) -> None:
    new_head = ListNode(val, self.head)
    self.head = new_head

  def addAtTail(self, val: int) -> None:
    list_ptr = self.head
    if not self.head:
      self.head = ListNode(val)
      return
    while list_ptr.next is not None:
      list_ptr = list_ptr.next
    list_ptr.next = ListNode(val)

  def addAtIndex(self, index: int, val: int) -> None:
    if not self.head:
      self.head = ListNode(val)
      return
    if index == 0:
      self.addAtHead(val)
      return
    
    list_ptr = self.head
    while list_ptr is not None and index != 1:
      list_ptr = list_ptr.next
      index -= 1
    if list_ptr and index == 1:
      list_ptr.next = ListNode(val, list_ptr.next)

  def deleteAtIndex(self, index: int) -> None:
    if not self.head:
      return False
    if index == 0:
      self.head = self.head.next
      return True

    list_ptr = self.head
    while list_ptr.next is not None and index != 1:
      list_ptr = list_ptr.next
      index -= 1
    if list_ptr.next and index == 1:
      list_ptr.next = list_ptr.next.next
      return True
    
    return False    


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)