class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        mapa = {}
        for i in range(len(s)):
            mapa[s[i]] = mapa.get(s[i], 0) + 1
            mapa[t[i]] = mapa.get(t[i], 0) - 1

        for v in mapa.values():
            if v:
                return False
        return True
            
        
        