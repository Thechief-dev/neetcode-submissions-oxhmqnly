class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        totalPrice = 0

        for i in range(1, len(prices)):
            buying = i - 1
            selling = i

            if prices[buying] < prices[selling]:
                totalPrice += prices[selling] - prices[buying]
        return totalPrice