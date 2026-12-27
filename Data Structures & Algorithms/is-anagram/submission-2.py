class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charMap = {} 
        
        for char in s: 
            if char not in charMap:
                charMap[char] = 1
            else:
                charMap[char] += 1
        
        for char in t:
            if char in charMap:
                charMap[char] -= 1
            else:
                return False

        # for value in charMap.values():
        #     if value != 0: 
        #         return False
        # return True

        allZeros = all(char == 0 for char in charMap.values())
        return allZeros