class Solution:
  def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
    max_streak_len = 0
    streak_len = 0
    for num in nums:
      if num == 1:
        streak_len += 1
      else:
        max_streak_len = max(max_streak_len, streak_len)
        streak_len = 0

    max_streak_len = max(max_streak_len, streak_len)
    return max_streak_len
        