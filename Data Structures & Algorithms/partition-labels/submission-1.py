class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hp = {}
        for i in range(len(s)):
            c = s[i]
            if hp.get(c) == None:
                hp[c] = [i, i]
            else:
                hp[c][1] = i
        
        res = []
        for i, j in hp.values():
            
            
            if not len(res):
                res.append([i,j])
                continue
            if i < res[-1][1]:
                res[-1][1] = max(res[-1][1], j)
            else:
                res.append([i, j])
        return [j - i + 1 for i, j in res]

            