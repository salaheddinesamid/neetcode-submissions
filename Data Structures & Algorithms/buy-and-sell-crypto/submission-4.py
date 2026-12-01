class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        for slow in range(len(prices) - 1):
            for fast in range(slow, len(prices)):
                profit = prices[fast] - prices[slow]

                if profit > max_profit:
                    max_profit = max(profit, max_profit)

        return max_profit