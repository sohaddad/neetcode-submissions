class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsum = nums[0]
        currsum = 0

        for n in nums:
            currsum = n if currsum < 0 else n + currsum
            maxsum = max(maxsum, currsum)

        return maxsum