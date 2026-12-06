from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        n = len(s)
        maxlen = 0
        charcount = defaultdict(int)
        left = right = 0

        def findrep(left, right):
            maxcharval = max(charcount.values())
            window = right - left + 1
            return (window - maxcharval) 

        while left <= right and right < n:
            char = s[right]
            charcount[char] += 1 

            while findrep(left, right) > k:
                charcount[s[left]] -= 1
                left += 1
            maxlen = max(maxlen, right -left + 1)
            right += 1
        return maxlen



        