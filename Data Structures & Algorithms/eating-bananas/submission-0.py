from math import ceil
class Solution:

    def total_hours(self, piles:List[int], mid: int):
        hour = 0
        for pile in piles:
            hour += ceil(pile/mid)
        return hour

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # total number of bananas = piles[i]
        # Total time = h
        # k = per hour rate for eating bananas
        # if pile[i]<k = can finish that pile but cannot take from another pile in this same hour

        # To find: minimum k to eat all bananas within h

        low = 1
        high = max(piles)
        ans = -1
        while low<=high:
            mid = (low+high)//2

            if self.total_hours(piles, mid) <=h:
                ans = mid
                high = mid - 1
            else:

                low = mid + 1
        return ans
