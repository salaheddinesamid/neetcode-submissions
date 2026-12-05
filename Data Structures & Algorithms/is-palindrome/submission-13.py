class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered_s = s.replace(" ", "")
        alpha_num_s = "".join(c.lower() for c in s if c.isalnum())

        left = 0
        right = len(alpha_num_s) - 1

        while left <= right:
            if alpha_num_s[left] != alpha_num_s[right]:
                return False

            left += 1
            right -= 1


        return True