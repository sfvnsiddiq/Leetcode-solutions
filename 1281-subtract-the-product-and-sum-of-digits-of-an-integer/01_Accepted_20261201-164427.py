class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        sum=0
        product=1
        while n>0:
            rem=n%10
            sum+=rem
            product*=rem
            n=n//10
        return product-sum