class Solution:
    def digitFrequencyScore(self, n: int) -> int:       
        d={}
        sum=0
        while n>0:
            rem=n%10
            if rem not in d:
                d[rem]=1
            else:
                d[rem]+=1
            n//=10
        for k,v in d.items():
            sum+=k*v
        return sum

