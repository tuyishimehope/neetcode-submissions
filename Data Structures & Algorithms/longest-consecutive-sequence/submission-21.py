class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0

        for num in seen:
            value = 0
            if num - 1 not in seen:
                i = num
                while i in seen:
                    value += 1
                    i += 1
                longest = max(longest, value)

        return longest
