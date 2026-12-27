class Solution:
  def removeElement(self, nums: List[int], val: int) -> int:
    for i in range(len(nums)):
      num = nums[i]
      if num == val:
        # swap with last most non-val element
        lastMostNonValIndex = self._lastMostNonValIndex(nums, i, val)
        if lastMostNonValIndex == -1: # we are done, currIndex is end of removedNums
          return i
          
        tmp = nums[lastMostNonValIndex]
        nums[lastMostNonValIndex] = num
        nums[i] = tmp
      
    return len(nums)

  def _lastMostNonValIndex(self, nums, currIndex, val):
    i = len(nums) - 1
    while i >= 0 and nums[i] == val:
      i -= 1
    
    if i < currIndex:
      return -1

    return i 
        