class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for i, num in enumerate(nums):
            if i != 0 and nums[i] == nums[i - 1]:
                continue
            target = -num
            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[left] + nums[right]
                if target - total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    continue
                if total < target:
                    left += 1
                if total > target:
                    right -= 1
        return result
