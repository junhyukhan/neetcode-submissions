class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # we loop over each num in nums
        # since we dont want duplicate numbers, we loop over starting from the next index
        # time complexity is O(n^2) maybe. not sure actually.
        ret = []
        visited = set()
        nums.sort()
        for i in range(len(nums)-2):
            for j in range(i+1, len(nums)-1):
                for k in range(j+1, len(nums)):
                    if nums[j] + nums[k] + nums[i] == 0:
                        if (nums[i], nums[j], nums[k]) not in visited:
                            ret.append([nums[i], nums[j], nums[k]])
                            visited.add((nums[i], nums[j], nums[k]))
        return list(ret)