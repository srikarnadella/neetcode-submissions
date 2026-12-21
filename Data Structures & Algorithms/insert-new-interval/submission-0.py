class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort()
        res = []
        for i in range(1, len(intervals)):
            i1 = intervals[i-1]
            i2 = intervals[i]
            if i2[0] <= i1[1]:
                i2[0] = i1[0]
                i2[1] = max(i1[1], i2[1])
            else:
                res.append(i1)
        res.append(intervals[-1])
        return res