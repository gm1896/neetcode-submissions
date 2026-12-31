class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numDict = {}

        for num in nums: 
            if num not in numDict:
                numDict[num] = 1
            else:
                numDict[num] += 1
        
        result = []
        result = sorted(numDict.keys(), key=lambda x: numDict[x], reverse=True)[:k]
        return result