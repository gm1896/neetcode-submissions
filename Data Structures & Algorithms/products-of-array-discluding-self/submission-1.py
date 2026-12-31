class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        numsLength = len(nums)
        output = [1] * numsLength

        prefix = 1
        for i in range(0,numsLength):
            output[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(numsLength-1,-1,-1):
            output[i] *= suffix
            suffix *= nums[i]
        
        return output