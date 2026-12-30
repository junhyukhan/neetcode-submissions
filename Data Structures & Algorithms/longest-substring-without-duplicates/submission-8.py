class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # also two pointers. maybe could be called a sliding window though.
        # we keep a count of alphabets.
        # we move r + 1 and keep track of the longest substring length
        # if we encounter a character we already have, we move l + 1 until we dont.
        # so we need a hash set to add/delete(remove) encountered characters.
        # time complexity: O(n)
        # space complexity: O(n)

        visited = set()
        l = r = 0
        ret = 0
        while r < len(s):
            if s[r] in visited:
                visited.remove(s[l])
                l += 1
            else:
                visited.add(s[r])
                r += 1
                ret = max(ret, r - l) # I first put this as the first line in the loop, which did not work.
        return ret