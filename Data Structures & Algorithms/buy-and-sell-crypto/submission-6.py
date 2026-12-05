class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0

        for slow in range(len(prices) - 1):
            for fast in range(slow + 1, len(prices)):
                profit = prices[fast] - prices[slow]

                if profit >= best:
                    best = max(best, profit)

        return best