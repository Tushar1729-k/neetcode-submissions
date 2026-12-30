# Definition for a pair.
# class Pair:
#   def __init__(self, key: int, value: str):
#     self.key = key
#     self.value = value
class Solution:
  def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
    all_states = []
    if len(pairs) == 0:
      return all_states
    elif len(pairs) == 1:
      all_states.append(pairs)
      return all_states
    
    # 2 <= len(pairs)
    # build each state to final sorted array/list
    
    for i in range(len(pairs)):
      to_insert = pairs[i]
      j = i-1
      # move everything right of j right 1 to make room for pairs[i]
      while j >= 0 and to_insert.key < pairs[j].key:
        pairs[j+1] = pairs[j]
        j -= 1
      pairs[j+1] = to_insert
      all_states.append(pairs.copy())

    return all_states


