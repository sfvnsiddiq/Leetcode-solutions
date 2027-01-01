class Solution:
    def isBoomerang(self, points: list[list[int]]) -> bool:
        x1 = points[1][0] - points[0][0]
        x2 = points[1][1] - points[0][1]
        y1 = points[2][0] - points[0][0]
        y2 = points[2][1] - points[0][1]

        res = (x1 * y2) - (x2 * y1)

        if res != 0:
            return True
        else:
            return False