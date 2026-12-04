class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if (len(hand) % groupSize != 0):
            return False 
        
        counts = defaultdict(int)
        nums = list(set(hand))
        heapq.heapify(nums)
        
        for h in hand:
            counts[h] += 1
        
        while nums:
            num = nums[0]
            for n in range(num, num + groupSize):
                if n in counts:
                    counts[n] -= 1
                    if (counts[n] == 0):
                        v = heapq.heappop(nums)
                        if (v != n):
                            return False
                else:
                    return False
        
        return True