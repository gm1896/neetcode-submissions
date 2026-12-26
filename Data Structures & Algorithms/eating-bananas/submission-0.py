class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        k = max(piles)
        low, high  = 1, k
        ans = high

        while (low <= high):
            mid  = (low+high) // 2
            total_hours = sum(math.ceil(p/mid) for p in piles)
            if (total_hours <= h):
                ans = mid
                high = mid - 1
            else: 
                low = mid + 1

        return ans