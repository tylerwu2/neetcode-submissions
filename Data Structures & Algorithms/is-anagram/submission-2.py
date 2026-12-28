class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if two strings are different lengths they cannot be anagrams
        if len(s) != len(t):
            return False

        # if two strings are the same
        if s == t:
            return True

        s_freq = {}
        for c in s:
            if c in s_freq:
                s_freq[c] += 1
            else:
                s_freq[c] = 1
        
        t_freq = {}
        for c in t:
            if c in t_freq:
                t_freq[c] += 1
            else:
                t_freq[c] = 1

        if s_freq == t_freq:
            return True
        return False
