class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # key is number value is where it appeared
        dict = {}
        for i in range(len(nums)):
            if nums[i] in dict:
                return nums[i]
            dict[nums[i]] = i
            