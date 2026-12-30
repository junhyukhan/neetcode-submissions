class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # two pointers
        # time complexity is O(n)
        # space complexity is O(1) as we only have ret, l, r
        # seems there is a dynamic programming solution too, which i should try.
        ret = 0

        l = 0
        r = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                ret = max(ret, prices[r] - prices[l])
            else:
                l = r
            r += 1
        return ret
