class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n = len(s)
        m = len(p)
        if m>n :
            return []
        cntP = Counter(p)
        cntCur = Counter(s[0:m])
        i,j = 0,m-1
        angs = []
        for i in range(n-m+1) :
            if s[i] in cntP :
                if cntCur == cntP:
                    angs.append(i)
            cntCur[s[i]]-=1
            if j+1<n:
                cntCur[s[j+1]]+=1
                j+=1
        return angs
        
