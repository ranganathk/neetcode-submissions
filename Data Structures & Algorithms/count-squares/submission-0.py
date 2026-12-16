class CountSquares:

    def __init__(self):
        self.ptsCount = defaultdict(int)
        self.pts = []

    def add(self, point: List[int]) -> None:
        self.pts.append(point)
        self.ptsCount[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        res = 0
        px, py = point
        for x, y in self.pts:
            if (x != px and y != py) and (abs(px - x) == abs(py -  y)):
                res += self.ptsCount[(x, py)] * self.ptsCount[(px, y)]

        return res
