class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best = 0
        i, j = 0, len(heights) - 1
        while i < j:
            a = (j - i) * min(heights[i], heights[j])
            best = max(best, a)
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        return best