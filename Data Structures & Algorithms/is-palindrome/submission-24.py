class Solution:
    def isPalindrome(self, s: str) -> bool:
        # time complexity is O(n) sicne we loop through the string s.
        # space complexity is O(1) as we only store l and r
        l = 0
        r = len(s) - 1
        while l <= r:
            while l<= len(s) and l <= r and not s[l].isalnum():
                l += 1
            while r > 0 and l <= r and not s[r].isalnum():
                r -= 1
            if l > r:
                break
            if s[l].lower() != s[r].lower():
                return False

            l += 1
            r -= 1
        return True