class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # we first sort our list.
        # then loop over each num in nums
        # then we use two pointers to find the triplets. 
        # time complexity is O(n^2) maybe. not sure actually.
        nums.sort() # sort the list in place. nlogn

        # [-1,0,1,2,-1,-4] original
        # [-4, -1,-1,0,1,2] sorted

        visited = set()
        ret = []

        for i in range(len(nums)-1):
            
            l = i + 1
            r = len(nums) - 1

            # print(i, l, r, [nums[i], nums[l], nums[r]])
            if nums[i] > 0:
                break
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                # -4 -1 2
                if total == 0:
                    if (nums[i], nums[l], nums[r]) not in visited:
                        ret.append([nums[i], nums[l], nums[r]])
                        visited.add((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1
                elif total < 0:
                    l += 1
                else:
                    r -= 1
        return ret

