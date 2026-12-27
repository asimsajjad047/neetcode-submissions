class Solution:
    def search(self, nums: List[int], target: int) -> int:
        leftP = 0
        rightP = len(nums) - 1
        while leftP <= rightP:
            midP = (leftP + rightP) // 2
            if nums[midP] == target:
                return midP
            elif nums[midP] > target:
                rightP = midP - 1
            elif nums[midP] < target:
                leftP = midP + 1
        return -1