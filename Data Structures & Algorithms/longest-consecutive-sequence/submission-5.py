class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0

        elements = set(nums)

        for num in nums:
            len_sequence = 1
            if num - 1 in elements:
                continue
            else:
                current = num
                while current + 1 in elements:
                    len_sequence += 1
                    current += 1

            longest = max(longest, len_sequence)

        return longest