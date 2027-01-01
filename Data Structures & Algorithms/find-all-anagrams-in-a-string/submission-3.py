class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n = len(s)
        m = len(p)
        if m>n :
            return []
        cntP = [0]*26
        cntCur = [0]*26
        for i in range(m) :
            cntP[ord(p[i])-ord('a')]+=1
            cntCur[ord(s[i])-ord('a')]+=1

        i,j = 0,m-1
        angs = []
        for i in range(n-m+1) :
            if cntP[ord(s[i])-ord('a')] and cntCur == cntP:
                    angs.append(i)
            cntCur[ord(s[i])-ord('a')]-=1
            if j+1<n:
                cntCur[ord(s[j+1])-ord('a')]+=1
                j+=1
        return angs
        
