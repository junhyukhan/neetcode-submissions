class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # time complexity is O(n)

        visited = set(nums) # O(n)
        ret = 0

        for num in visited:
            if num - 1 not in visited:
                temp = 1
                while num + temp in visited:
                    temp += 1
                ret = max(ret, temp)
        return ret
                
