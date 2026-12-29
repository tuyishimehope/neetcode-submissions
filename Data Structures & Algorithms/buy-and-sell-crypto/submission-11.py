class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 1
        profit = 0

        while left < right and right <= len(prices) - 1:
            profit = max(prices[right] - prices[left], profit)
            if prices[left] > prices[right]:
                left = right
            right += 1

        return profit