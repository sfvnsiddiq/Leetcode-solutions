class Solution:
    def canAliceWin(self, n: int) -> bool:
        stones=10
        result=False
        while n>=stones:
            n-=stones
            stones-=1
            result=not result
        return result

        



        