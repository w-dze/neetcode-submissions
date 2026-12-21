from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target_frequency = Counter(t)
        window = Counter()
        have = 0
        need = len(target_frequency)
        l = 0

        min_len = float('inf')
        best_l = 0
        best_r = 0

        for r in range(len(s)):
            char = s[r]
            window[char] += 1

            #when window just become satisfied with the frequency
            if char in target_frequency and window[char] ==target_frequency[char]:
                have +=1
            
            while have == need:
                #calculate the current window length
                minimum_length = r-l+1
                if minimum_length < min_len:
                    min_len = minimum_length
                    best_l = l
                    best_r = r
                #decrease the frequency
                window[s[l]]-=1
                #check if removing the character makes a requirement no longer satisified
                if s[l] in target_frequency and window[s[l]] < target_frequency[s[l]]:
                    have -=1
                #increment l    
                l+=1    
        if min_len == float("inf"):
            return ""
        else:
            return s[best_l: best_r+1]        