class Solution:
    def minWindow(self, s: str, t: str) -> str:

        S, T = len(s), len(t)
        if T > S:
            return ""
        
        t_chars = {}
        for c in t:
            if c not in t_chars:
                t_chars[c] = 1
            else:
                t_chars[c] += 1
        
        min_w = 10**6
        w_chars = {}
        l = 0
        start = -1
        have = 0
        need = len(t_chars)

        for r in range(S):
            c = s[r]
            if c not in w_chars:
                w_chars[c] = 1
            else:
                w_chars[c] += 1
        
            if c in t_chars and t_chars[c] == w_chars[c]:
                have += 1
            
            while have == need:
                w = r - l + 1
                if w < min_w:
                    min_w = w
                    start = l

                k = s[l]
                if k in t_chars and t_chars[k] == w_chars[k]:
                    have -= 1
                
                #if w_chars[k] == 1:
                 #   del w_chars[k]
                #else:
                w_chars[k] -= 1
                
                l += 1

        if min_w == 10**6:
            return ""
        
        return s[start:start+min_w]


