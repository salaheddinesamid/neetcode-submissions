class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        nums.sort()
        elements = set(nums)

        longest = 0

        for num in nums:
            if num - 1 not in elements:
                current = num
                seq_length = 1
                while current + 1 in elements:
                    current += 1
                    seq_length += 1
                    
                longest = max(seq_length, longest)

        return longest