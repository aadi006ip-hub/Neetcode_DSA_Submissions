class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left, right = 0, n - 1
        max_water = 0

        while left < right:
            width = right - left
            curr_water = min(heights[left], heights[right]) * width
            max_water = max(max_water, curr_water)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return max_water

