class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        result = []
        for slow in range(len(nums) - 2):
            left = slow + 1
            right = len(nums) - 1

            # Skip duplicate first numbers
            if slow > 0 and nums[slow] == nums[slow - 1]:
                continue


            while left < right:
                s = nums[slow] + nums[left] + nums[right]

                if s == 0:
                    result.append([nums[slow], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                elif s < 0:
                    left += 1

                else :
                    right -= 1

        return result