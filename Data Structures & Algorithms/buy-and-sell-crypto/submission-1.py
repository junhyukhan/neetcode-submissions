class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ret = 0

        l = 0
        r = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                ret = max(ret, prices[r] - prices[l])
                r += 1
            else:
                l = r
                r += 1
        return ret
