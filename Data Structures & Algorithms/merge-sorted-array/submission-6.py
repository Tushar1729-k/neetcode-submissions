class Solution:
  def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    """
    Do not return anything, modify nums1 in-place instead.
    """
    nums1_idx = 0
    nums2_idx = 0
    
    while nums1_idx < len(nums1) and nums2_idx < len(nums2):
      if nums1_idx >= m:
        nums1[nums1_idx] = nums2[nums2_idx]
        nums1_idx += 1
        nums2_idx += 1
      elif nums1[nums1_idx] <= nums2[nums2_idx]:
        nums1_idx += 1
      elif nums1[nums1_idx] > nums2[nums2_idx]:
        # don't swap; push all elems from nums1[nums1_idx] right 1
        for j in range(len(nums1)-1, nums1_idx, -1):
          nums1[j] = nums1[j-1]
        nums1[nums1_idx] = nums2[nums2_idx]
        nums2_idx += 1
        nums1_idx += 1
        m += 1
      print('end of iteration, nums1_idx, nums2_idx= ' + str(nums1_idx) + ', ' + str(nums2_idx) + ': ' + str(nums1))
        