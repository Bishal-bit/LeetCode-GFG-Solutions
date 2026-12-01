class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i,n= 0, len(nums)       #Initialize i as 0
        for j in range(n) :
            #If nums[j]!=0 then do swap b/w nums[i], nums[j] and increment i
            if nums[j]!=0 :
                nums[i], nums[j]= nums[j], nums[i]
                i+=1
            
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna