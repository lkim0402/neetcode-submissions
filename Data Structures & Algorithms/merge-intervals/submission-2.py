class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals, key=lambda x: x[0])

        res = [ intervals[0] ]
        for i in range(1, len(intervals)):
            prev = res[-1]
            cur = intervals[i]
            if cur[0] <= prev[1]:
                newList = [min(prev[0], cur[0]), max(prev[1], cur[1])]
                res.pop()
                res.append(newList)
            else:
                res.append(cur)
        return res
