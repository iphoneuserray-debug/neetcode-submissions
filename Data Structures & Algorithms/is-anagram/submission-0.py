class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hp = {}
        for i in s:
            if not hp.get(i):
                hp[i] = 1
            else:
                hp[i] += 1
        
        for i in t:
            if not hp.get(i):
                return False
            else:
                hp[i] -= 1
        
        for i, j in hp.items():
            if j != 0:
                return False
        return True