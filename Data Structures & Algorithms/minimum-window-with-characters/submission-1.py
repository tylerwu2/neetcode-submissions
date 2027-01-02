class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # if s is shorter than t, not possible to find a substring
        if len(s) < len(t):
            return ""
        # create hashmap to track substring
        t_freq = {}
        for c in t:
            t_freq[c] = t_freq.get(c, 0) + 1
        
        # shortest substring always bounded by characters in the substring, can use this to eliminate possible starts
        window = {}
        shortest = float('inf')
        substring = ""
        have = 0
        need = len(t_freq)
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = window.get(c, 0) + 1

            if c in t_freq and window[c] == t_freq[c]:
                have += 1
            
            while have == need:
                if r - l + 1 < shortest:
                    shortest = r - l + 1
                    substring = s[l:r+1]
                
                window[s[l]] = window[s[l]] - 1
                if s[l] in t_freq and window[s[l]] < t_freq[s[l]]: 
                    have -=1
                l += 1

        return substring


        