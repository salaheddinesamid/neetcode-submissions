class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        

        count = {}
        max_freq = 0
        left = 0
        result = 0

        for right in range(len(s)):
            count[s[right]] = 1 + count.get(s[right], 0)
            window_length = right - left + 1

            max_freq = max(max_freq, count.get(s[right], 0))

            replacements = window_length - max_freq

            if replacements > k:
                count[s[left]] -= 1
                left += 1

            result = max(result, right - left + 1)

        return result