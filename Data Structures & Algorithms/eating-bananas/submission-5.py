class Solution:
    def checkK(self, piles, k, h):
        hours = 0
        for index, number in enumerate(piles):
            if number % k != 0:
                hours = hours + number//k + 1
            else:
                hours = hours + number//k
        return hours <= h
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxK = max(piles)
        left = 1
        while left <= maxK:
            midpoint = (left + maxK) // 2
            if self.checkK(piles, midpoint, h) == False:
                left = midpoint + 1
            elif midpoint == 1 or (self.checkK(piles, midpoint, h) == True and self.checkK(piles, midpoint-1, h) == False):
                return midpoint
            else:
                maxK = midpoint - 1


