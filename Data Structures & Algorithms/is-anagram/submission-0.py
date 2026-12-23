from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        
        freq_map_s = Counter(s)
        freq_map_t = Counter(t)

        for key in freq_map_s:
            if(freq_map_s[key]!=freq_map_t[key]):
                return False
        
        return True
        