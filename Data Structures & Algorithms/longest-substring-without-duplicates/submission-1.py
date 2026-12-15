class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        if len(s) == 0:
            return 0
        i, j = 0, 1
        string = s[i:j]
        while i < j and j < len(s):

            
            if s[j] not in string:
                if (j - i) > length:
                    length = j - i
            else:
                while True:
                    string = string[1:]
                    i += 1
                    if s[j] not in string:
                        break
            string += s[j]
            j += 1
        return length + 1
