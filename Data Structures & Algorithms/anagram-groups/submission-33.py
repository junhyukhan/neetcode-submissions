class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # time O(n)
        # space O(n) excluding the output list.
        ret = []
        visited = defaultdict(list)

        for word in strs:
            alpha = [0] * 26 # only lowercase alphabets
            for i in word:
                alpha[ord('a') - ord(i)] += 1
            idx = tuple(alpha)
            visited[idx].append(word)

        for v in visited.values():
            ret.append(v)

        return ret
