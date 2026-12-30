class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) -1
        first = nums[0]
        last = nums[len(nums)-1]
        while left <= right:
            middle = (left + right) // 2
            if nums[middle] == target:
                return middle
            elif nums[middle] < target and nums[middle] >= first:
                left = middle + 1
            elif nums[middle] < target and target < first:
                left = middle + 1
            elif nums[middle] < target and target > last:
                right = middle - 1
            
            elif nums[middle] > target and target >= first:
                right = middle - 1
            elif nums[middle] > target and target < first and nums[middle] >= first:
                left = middle + 1
            elif nums[middle] > target and target < first:
                right = middle - 1

        return -1