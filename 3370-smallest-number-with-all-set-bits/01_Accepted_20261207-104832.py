class Solution:
    def smallestNumber(self, n: int) -> int:
        p = 1

        while p <= n:
            p *= 2

        return p-1