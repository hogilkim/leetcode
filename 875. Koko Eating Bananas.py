# Nov 28, 2026 875-2
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        speed = max(piles)

        l, r = 1, speed

        while l < r:
            mid = (l + r) // 2

            total_time = sum(math.ceil(banana / mid) for banana in piles)

            if total_time > h:
                l = mid + 1

            else:
                r = mid

        return l


import math


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def possible(speed):
            hours = 0

            for num in piles:
                hours += math.ceil(num / speed)

            return hours <= h

        low, high = 1, max(piles)

        while low < high:
            mid = (low + high) // 2

            if possible(mid):
                high = mid
            else:
                low = mid + 1

        return low
