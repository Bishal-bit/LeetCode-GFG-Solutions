class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        exor1=exor2=0           #Initialize 2 exors as 0
        for i in range(n) :
            exor1^=nums[i]          #Do exor operation with elements
            exor2^=i                #Do exor operation with indices
        exor2^=n            #Do exor operation with n
        return exor1^exor2  #Return exor1^exor2    


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna