class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        # n is range
        # m is the divisor
        sum_not_divisible=0
        sum_divisible=0

        for i in range(1,n+1):
            if i%m!=0:
                sum_not_divisible+=i
            else:
                sum_divisible+=i
        return sum_not_divisible-sum_divisible

        