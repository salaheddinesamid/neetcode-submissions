class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered_s = "".join(c.lower() for c in s if c.isalnum())

        left = 0
        right = len(filtered_s) - 1

        while left <= right:
            if filtered_s[left] != filtered_s[right]:
                return False

            left += 1
            right -= 1

        return True