# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        first, last = 1,n

        while (first <= last):
            mid = (first+last) // 2
            isBad = isBadVersion(mid)

            if (isBad == True):
                last = mid-1
            elif(isBad == False):
                first = mid+1
        return first