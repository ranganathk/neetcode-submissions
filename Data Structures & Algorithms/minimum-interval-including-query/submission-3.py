class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key = lambda i: i[0])
        minHeap = []
        res, i = {}, 0
        query_copy = queries.copy()
        query_copy.sort()

        for q in query_copy:
            # Add add the valid intervals to the heap if its start value is less than equal to the query
            # Note: The greater than end condition has not been added here
            while (i < len(intervals) and intervals[i][0] <= q):
                l, r = intervals[i]
                heapq.heappush(minHeap, (r - l + 1, r))
                i += 1
            
            # Pop all the older intervals from the heap if its end value is larger than the query (q) value 
            while (minHeap and minHeap[0][1] < q):
                heapq.heappop(minHeap)
            
            # Append the result to the hashmap
            res[q] = minHeap[0][0] if minHeap else -1
        
        return [res[q] for q in queries]