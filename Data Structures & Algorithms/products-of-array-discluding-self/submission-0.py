class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        zero_count = nums.count(0)
        if zero_count > 1: 
            return [0] * len(nums)
        if zero_count == 1: 
            result = math.prod(x for x in nums if x != 0)
            return [result if x == 0 else 0 for x in nums]    

        allNumsProduct = math.prod(nums)
        result = []
        for num in nums:
            result.append(allNumsProduct//num)
        return result
