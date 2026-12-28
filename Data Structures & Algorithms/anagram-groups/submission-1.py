class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)

        for s in strs:
            chrs = [0] * 26
            for c in s:
                chrs[ord(c) - ord("a")] += 1
            anagrams[tuple(chrs)].append(s)
        return list(anagrams.values())