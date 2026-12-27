class Solution:
  def replaceElements(self, arr: List[int]) -> List[int]:
    # right to left scan pass
    max_so_far = -1
    for i in range(len(arr)-1, 0, -1):
      old_val = arr[i]
      arr[i] = max_so_far
      max_so_far = max(old_val, max_so_far)
    
    arr[0] = max_so_far
    return arr