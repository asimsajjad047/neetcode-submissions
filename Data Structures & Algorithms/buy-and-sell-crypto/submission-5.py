class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy = 0
        sell = 0
        while sell < len(prices):
            tempProfit = prices[sell] - prices[buy]
            if tempProfit > profit:
                print(buy, sell, tempProfit, profit)
                profit = tempProfit
            if prices[sell] < prices[buy]:
                buy = sell
            else:
                sell = sell + 1
        return profit