class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        n = len(s1)
        if len(s2) != n :
            return False 
        
        diff = []

        for i in range(n) :
            if s1[i] != s2[i] :
                diff.append(i)
        
        k = len(diff)
        if k != 0 and k != 2 :
            return False
        elif k == 0 :
            return True
        
        l,r = diff
        if s1[l] == s2[r] and s1[r] == s2[l] :
            return True
        return False
        
