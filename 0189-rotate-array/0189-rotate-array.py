class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        k%=n
        #Do whole list reverse
        #0---(k-1)th index elements to be reversed
        #k---(n-1)th index elements to be reversed
        nums.reverse()
        nums[ :k]=reversed(nums[ :k])
        nums[k: ]=reversed(nums[k: ])

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna