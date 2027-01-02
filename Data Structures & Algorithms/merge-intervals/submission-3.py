class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals, key = lambda x: x[0])
        curr_start = intervals[0][0]
        curr_end = intervals[0][1]
        res = []
        for i in intervals:
            if i[0] <= curr_end:
                if i[1] > curr_end:
                    curr_end = i[1]
            else:
                res.append([curr_start, curr_end])
                curr_start = i[0]
                curr_end = i[1]
        res.append([curr_start, curr_end])
        return res