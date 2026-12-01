class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()

        for slow in range(len(nums) -2):

            if slow > 0 and nums[slow] == nums[slow - 1]:
                continue
            
            left, right = slow + 1, len(nums) -1

            while left < right:
                s = nums[slow] + nums[left] + nums[right]

                if s < 0:
                    left += 1

                elif s > 0:
                    right -= 1

                else:
                    result.append([nums[slow], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Skip duplicate right values
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return result