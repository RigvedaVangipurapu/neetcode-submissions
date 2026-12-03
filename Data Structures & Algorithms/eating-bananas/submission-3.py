from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def checktime(k):
            ans = 0
            for p in piles:
                ans += ceil(p/k)
            return ans

        minspeed = 1
        maxspeed = max(piles)
        res = maxspeed

        if h < len(piles):
            return -1

        k = (minspeed + maxspeed) // 2

        while minspeed <= maxspeed:
            k = (minspeed + maxspeed)//2

            time = checktime(k)

            if time > h:
                minspeed = k + 1
            
            if time <= h:
                maxspeed = k - 1
                res = min(res, k)
        return res


        