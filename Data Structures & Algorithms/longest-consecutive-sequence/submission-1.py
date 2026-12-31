class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet: 
            if num-1 not in numSet:
                current_num = num
                streak = 1
                while(current_num+1 in numSet): 
                    current_num += 1
                    streak += 1
                longest = max(longest,streak)
        return longest
