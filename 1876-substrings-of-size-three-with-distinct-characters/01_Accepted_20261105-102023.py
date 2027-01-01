class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        l=[]
        count=0
        for i in range(len(s)):
            l.append(set(s[i:i+3]))
        for j in l:
            if len(j)==3:
                count+=1
        return count
