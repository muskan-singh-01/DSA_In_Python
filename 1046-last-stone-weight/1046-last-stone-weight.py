
import heapq

class Solution:
    def lastStoneWeight(self, stones):

        # Convert into Max Heap
        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        while len(stones) > 1:

            # Remove two heaviest stones
            first = -heapq.heappop(stones)
            second = -heapq.heappop(stones)

            # Smash stones
            if first != second:
                new_stone = first - second
                heapq.heappush(stones, -new_stone)

        # Return remaining stone
        return -stones[0] if stones else 0
        