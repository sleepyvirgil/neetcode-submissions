class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # need every c in t including dupe in window -> hashmap for T 
        # window hashmap (for chars already in t)
        # while valid shrink window to get minimum size
        # add character into window, if it is valid, shrink window
        # valid: have what we need

        S, T = len(s), len(t)
        if S < T: 
            return ""

        # build t_chars
        t_chars = {}
        for c in t:
            if c not in t_chars:
                t_chars[c] = 1
            else: 
                t_chars[c] += 1

        # set vars for window
        min_w = 10**6
        start_index = -1
        l = 0
        have = 0
        need = len(t_chars)
        window_chars = {}

        for r in range(S):
            # add char to window_chars
            c = s[r]
            if c not in window_chars:
                window_chars[c] = 1
            else:
                window_chars[c] += 1

            # update have
            if c in t_chars and window_chars[c] == t_chars[c]:
                have += 1

            # check window validity and shrink while valid
            while have == need:
                # window valid, get window info
                w = (r - l) + 1
                if w < min_w:
                    start_index = l
                    min_w = w
                
                # CHECK if removing s[l] breaks requirement
                left_char = s[l]
                if left_char in t_chars and window_chars[left_char] == t_chars[left_char]:
                    have -= 1
                
                # update window_chars
                if window_chars[left_char] == 1:
                    del window_chars[left_char]
                else:  
                    window_chars[left_char] -= 1

                l += 1
        
        if min_w == 10**6:
            return ""
    
        return s[start_index:start_index+min_w]


