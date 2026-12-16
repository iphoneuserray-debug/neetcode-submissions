class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) == 0:
            return ""
        hp = {}
        res = "*" * len(s)
        for c in t:
            hp[c] = hp.get(c, 0) + 1

        i, j = 0, 0
        empty_window = True
        while i <= j and j < len(s):
            if s[j] not in t:
                if empty_window:
                    i += 1
                
            else:
                empty_window = False
                hp[s[j]] -= 1
                if max(hp.values()) <= 0:
                    while i < j:
                        if hp.get(s[i]) and hp[s[i]] < 0:
                            hp[s[i]] += 1
                            i += 1
                        elif hp.get(s[i]) == None:
                            i += 1
                        else:
                            break
                            
                    if (j - i + 1) <= len(res):
                        res = s[i:j+1]
                
                    
            j += 1
        if "*" in res:
            return ""
        return res