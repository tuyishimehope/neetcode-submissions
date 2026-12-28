class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maximum = min(heights[0], heights[1]) * 1

        left, right = 0, len(heights) - 1

        while left <= right:
            width = right - left
            height = min(heights[right], heights[left])
            area = width * height
            maximum = max(maximum, area)
            if heights[right] > heights[left]:
                left += 1
            else:
                right -= 1
        
        return maximum