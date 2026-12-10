"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start_times = [intv.start for intv in intervals]
        end_times = [intv.end for intv in intervals]
        start_times.sort()
        end_times.sort()
        i,j = 0, 0
        count, max_count = 0, 0


        while i < len(start_times) and j < len(end_times):
            if start_times[i] < end_times[j]:
                count += 1
                i += 1
            elif start_times[i] == end_times[j]:
                i += 1
                j += 1
            else:
                count -= 1
                j += 1
            max_count = max(max_count, count)

        return max_count
             
                
