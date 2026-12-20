class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxPro = 0

        if not prices:
            return maxPro
        
        for i in range(len(prices) - 1):
            for j in range(i + 1, len(prices)):
                diff =   prices[j] - prices[i]
                if maxPro > diff:
                    continue
                
                print("Aralarindaki fark: ", diff)
                maxPro = max(maxPro, diff)
        
        return maxPro