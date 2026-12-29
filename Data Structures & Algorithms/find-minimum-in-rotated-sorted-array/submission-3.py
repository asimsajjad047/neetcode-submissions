class Solution:
    def findMin(self, nums: List[int]) -> int:
        right = len(nums) - 1
        left = 0
        first = nums[0]
        if first <= nums[right]:
            return first
        while left < right:
            midpoint = ((right+left) // 2)
            if (nums[midpoint] > nums[midpoint+1]):
                return nums[midpoint+1]
            elif nums[midpoint] > first:
                left = midpoint + 1
            elif nums[midpoint] < first:
                right = midpoint 