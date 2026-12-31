class Solution:
    from collections import defaultdict
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        stringsDict = {}
        result = defaultdict(list)

        for string in strs: 

            count = [0] * 26

            for char in string: 
                count[ord(char) - ord('a')] += 1

            key = tuple(count)
            result[key].append(string)
        return list(result.values())
