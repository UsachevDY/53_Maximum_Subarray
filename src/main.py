from typing import List

# Kadane's algorithm O(N)'
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = 0
        max_sum = float("-inf")
        for num in nums:
            current_sum += num
            max_sum = max(max_sum, current_sum)
            if current_sum < 0:
                current_sum = 0
        return max_sum

# Divide and conquer O(N log N)
# class Solution:
#     def maxSubArray(self, nums: List[int]) -> int:
#         return self.find_max(nums, 0, len(nums) - 1)
#
#     def find_max(self, nums, left, right):
#         if left == right:
#             return nums[left]
#
#         middle_pos = (right + left) // 2
#         left_sum = self.find_max(nums, left, middle_pos)
#         right_sum = self.find_max(nums, middle_pos+1, right)
#         middle_sum = self.sum_array_elements(nums, left, right, middle_pos)
#
#         return max(left_sum, right_sum, middle_sum)
#
#     def sum_array_elements(self, nums, left, right, middle_pos):
#         max_sum = -99999999999999
#         current_sum = 0
#         for i in range(middle_pos, left - 1, -1):
#             current_sum = nums[i] + current_sum
#             if current_sum > max_sum:
#                 max_sum = current_sum
#
#         current_sum = max_sum
#         for i in range(middle_pos+1, right + 1):
#             current_sum = nums[i] + current_sum
#             if current_sum > max_sum:
#                 max_sum = current_sum
#         return max_sum


