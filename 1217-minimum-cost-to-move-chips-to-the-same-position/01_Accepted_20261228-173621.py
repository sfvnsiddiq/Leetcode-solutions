class Solution:
    def minCostToMoveChips(self, position: list[int]) -> int:
        
        e = 0
        o = 0

        for i in position:
            if i % 2 == 0:
                e += 1
            else:
                o +=1 
        
        return min(o, e)