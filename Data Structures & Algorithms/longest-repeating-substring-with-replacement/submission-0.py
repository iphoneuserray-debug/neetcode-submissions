class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) <= 1:
            return len(s)
        res = 1
        i, j = 0, 1
        maxf = 0
        hp = {s[0]: 1}
        while i < j and j < len(s):
            hp[s[j]] = hp.get(s[j], 0) + 1
            maxf = max(maxf, hp[s[j]])

            if (j - i + 1 - maxf) > k:
                hp[s[i]] -= 1
                i += 1
            if (j - i + 1) > res:
                res = j - i + 1
            j += 1
        return res