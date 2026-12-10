class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        max_profit = []
        min_capital = [(c, p) for c, p in zip(capital, profits)]

        heapq.heapify(min_capital)

        for _ in range(k):
            while min_capital and min_capital[0][0] <= w:
                c, p = heapq.heappop(min_capital)
                heapq.heappush_max(max_profit, p)
            if max_profit:
                w += heapq.heappop_max(max_profit)

        return w    