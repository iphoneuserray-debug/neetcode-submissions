class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        i = 0
        res = 0
        total = 0
        while i < len(gas):
            if cost[i] > (total + gas[i]):
                total = 0
                res = i + 1
            else:
                total = total + gas[i] - cost[i]
            i += 1
        return res
