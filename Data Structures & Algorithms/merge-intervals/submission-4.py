class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        [[1,5], [1,3], [2,6], [10,11]]
        [1,5]
        [1,6]
        """
        if len(intervals) == 0:
            return []

        intervals.sort(key=lambda x: x[0])

        out = []
        
        prev = intervals[0]
        for pair in intervals:

            if pair[0] <= prev[1]:
                # overlap
                prev[1] = max(prev[1], pair[1])
            else:
                out.append(prev)
                prev = pair

            # print(out)
        out.append(prev)

        return out
                
