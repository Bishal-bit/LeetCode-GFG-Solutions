class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n=len(nums)
        low, high=0, n-1
        ans=n
        while low<= high :
            mid=low+ (high-low)//2
            if target<= nums[mid] :
                ans=mid
                high=mid-1
            else :
                low=mid+1
        return ans


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna