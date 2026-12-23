class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        sell = 1
        buy = 0
        result = 0

        while sell < len(prices):
            if prices[sell] > prices[buy]:
                result = max(result, prices[sell] - prices[buy])
                sell += 1
            else:
                buy = sell
                sell += 1
        
        return result