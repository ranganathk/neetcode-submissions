class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if (len(hand) % groupSize != 0):
            return False 
        
        counts = defaultdict(int)
        minH = list(set(hand))
        heapq.heapify(minH)
        
        for h in hand:
            counts[h] += 1
        
        while minH:
            num = minH[0]
            for n in range(num, num + groupSize):
                if n in counts:
                    counts[n] -= 1
                    if (counts[n] == 0):
                        if (n != minH[0]):
                            return False
                        heapq.heappop(minH)
                else:
                    return False
        
        return True

                    
                    

            
        

        