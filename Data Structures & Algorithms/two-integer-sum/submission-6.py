class Solution:
    #def twoSum1(self, nums: List[int], target: int) -> List[int]:
        
        #for slow in range(len(nums) - 1):
            #for fast in range(slow + 1, len(nums)):
                #s = nums[slow] + nums[fast]

                #if s == target:
                    #return [slow, fast]

        #return []

        def twoSum(self, nums: List[int], target: int) -> List[int]:
            m = {}

            for i in range(len(nums)):
                r = target - nums[i]

                if r in m:
                    return [m[r], i]
                m[nums[i]] = i