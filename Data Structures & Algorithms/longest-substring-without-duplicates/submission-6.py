class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left , right = 0, 0
        n = len(s)
        seen = set()
        maxlen = 0

        while left<= right and right < n:
            if s[right] in seen:

                while s[left]!= s[right]:
                    seen.remove(s[left])
                    left += 1
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            maxlen = max(maxlen , right - left + 1)
            right += 1
        return maxlen





        