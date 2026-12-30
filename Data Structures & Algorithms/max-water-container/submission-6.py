class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # two pointers but we cant sort as that loses the purpose of the problem
        l = 0
        r = len(heights) - 1
        ret = 0
        while l < r:
            ret = max(ret, min(heights[l], heights[r]) * (r - l))
            print(l, r)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return ret