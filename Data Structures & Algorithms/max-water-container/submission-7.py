class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # two pointers but we cant sort as that loses the purpose of the problem
        # time complexity is O(n)
        # space complexity is O(1)
        l = 0
        r = len(heights) - 1
        ret = 0
        while l < r:
            ret = max(ret, min(heights[l], heights[r]) * (r - l))
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return ret