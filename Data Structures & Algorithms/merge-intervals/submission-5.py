class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            i1 = res[-1]
            i2 = intervals[i]

            if i2[0] <= i1[1]:
                i1[1] = max(i2[1], i1[1])
            else:
                res.append(i2)
        return res