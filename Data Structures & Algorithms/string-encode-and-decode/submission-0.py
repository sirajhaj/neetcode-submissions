class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for st in strs :
            res.append(str(len(st))+'#'+st)
        return "".join(res)


    def decode(self, s: str) -> List[str]:
        res = []
        n = len(s)
        i = 0

        while i < n :
            j = i

            while j<n and s[j] != '#' :
                j+=1
            length = int(s[i:j])
            res.append(s[j+1:j+length+1])
            i = j+length+1
            
        return res


