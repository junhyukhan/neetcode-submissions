class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # problem states you should solve it in O(n) without using division
        # time complexity: O(n)
        # space complexity: O(1) excluding the output list.
        # i got the answer without hints but kept getting the details with the loops wrong
        # especially having to *= for both ret[i] and prev
        # the example had 1 1 2 8 on the first loop, so i couldn't tell right away something was wrong as the final answer seemed very close: 48 24 6 8.
        # struggled figuring out the correct solution.

        ret = [1] * len(nums)

        # 1 2 4 6
        # 1 1 2 8
        # 48 24 6 1
        # 48 24 12 8

        prev = 1
        for i in range(1, len(nums)):
            ret[i] *= nums[i-1] * prev
            prev *= nums[i-1]

        prev = 1
        for i in range(len(nums)-2,-1,-1):
            ret[i] *= nums[i+1] * prev
            prev *= nums[i+1]

        return ret

