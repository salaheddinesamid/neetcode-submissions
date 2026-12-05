class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        m = {}

        for i in range(len(numbers)):
            r = target - numbers[i]

            if r in m:
                return [m[r] + 1, i + 1]

            m[numbers[i]] = i