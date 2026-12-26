class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        hp = {}
        for n in hand:
            hp[n] = hp.get(n, 0) + 1
        
        for n in hand:
            start = n
            while hp.get(start - 1):
                start -= 1
            while start <= n:
                while hp[start]:
                    for i in range(start, start + groupSize):
                        if not hp.get(i):
                            return False
                        hp[i] -= 1
                start += 1
        return True

            