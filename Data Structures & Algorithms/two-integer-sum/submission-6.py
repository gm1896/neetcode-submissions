class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsDict = {}

        for num in range(0, len(nums)):
            complement = target - nums[num]
            if complement in numsDict:
                return [numsDict[complement], num]
            else: 
                numsDict[nums[num]] = num

            