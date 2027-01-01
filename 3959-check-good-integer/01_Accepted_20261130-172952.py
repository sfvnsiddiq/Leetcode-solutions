class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digitsum=0
        squaresum=0
        while n>0:
            rem=n%10
            digitsum+=rem
            squaresum+=rem**2
            n=n//10
        return squaresum-digitsum>=50