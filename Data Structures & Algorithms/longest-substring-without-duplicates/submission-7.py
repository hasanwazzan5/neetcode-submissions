class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        i, j = 0, 0
        seen = set()
        while j < len(s):
            if s[j] not in seen:
                seen.add(s[j])
                best = max(best, j-i+1)
                # print(s[i:j+1])
            else:
                # print(s[i:j])
                # i += s[i:j].index(s[j]) + 1
                # print(i)
                while s[i] != s[j]:
                    seen.remove(s[i])
                    i += 1
                i += 1

            j += 1
        
        return best

