import heapq


class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stoneheap = [-1 * stone for stone in stones]
        heapq.heapify(stoneheap)
        while len(stoneheap) > 1:
            stone1 = heapq.heappop(stoneheap)
            stone2 = heapq.heappop(stoneheap)

            if stone1 == stone2:
                continue

            heapq.heappush(stoneheap, -1 * abs(stone1 - stone2))

        return stoneheap[0] * -1 if len(stoneheap) > 0 else 0
