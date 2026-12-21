class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort()
        res = []
        for i in range(1, len(points)):
            i1 = points[i-1]
            i2 = points[i]
            if i2[0] <= i1[1]:
                i2[1] = min(i1[1], i2[1])
            else:
                res.append(i1)
        res.append(points[-1])

        return len(res)
        