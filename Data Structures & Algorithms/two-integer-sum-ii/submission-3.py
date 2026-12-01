class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        result = []

        left, right = 0, len(numbers) - 1

        while left < right:
            s = numbers[left] + numbers[right]

            if s == target and left != right:
                return [left + 1, right + 1]

            elif s > target:
                right -= 1

            else:
                left += 1