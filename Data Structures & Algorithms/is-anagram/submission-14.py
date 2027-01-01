class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # time O(n)
        # space O(n)

        chars = defaultdict(int)

        for i in s:
            chars[i] += 1
        
        for i in t:
            chars[i] -= 1
        
        for i in chars.values():
            if i != 0:
                return False
        return True