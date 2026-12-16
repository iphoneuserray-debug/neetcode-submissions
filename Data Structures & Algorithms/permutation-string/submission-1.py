class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hp = {}
        for c in s1:
            hp[c] = hp.get(c, 0) + 1
        i, j = 0, 0

        while i <= j and j < len(s2):
            print(hp)
            if max(hp.values()) == 0:
                return True
                    
            if hp.get(s2[j]) != None:
                if hp.get(s2[j]) <= 0:
                    while hp.get(s2[j]) <= 0:
                        hp[s2[i]] += 1
                        i += 1
                hp[s2[j]] -= 1
            else:
                while i <= j and hp.get(s2[i]) != None:
                    hp[s2[i]] += 1
                    i += 1
                i += 1
            j += 1

        if max(hp.values()) == 0:
                return True
        return False