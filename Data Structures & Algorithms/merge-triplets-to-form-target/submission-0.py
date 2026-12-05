class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        res = set()

        for trip in triplets:
            a, b, c = trip
            x, y, z = target

            if (a > x or b > y or c > z):
                continue

            for index, value in enumerate(trip):
                if value == target[index]:
                    res.add(index)

        return len(res) == 3
