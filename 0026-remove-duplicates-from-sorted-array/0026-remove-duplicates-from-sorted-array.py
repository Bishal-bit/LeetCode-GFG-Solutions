class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i, n= 0, len(nums)      #Initialize i as 0
        for j in range(n) :
            #If nums[j]!=nums[i] then update nums[i+1] as nums[j], increment i
            if nums[j]!=nums[i] :
                nums[i+1]=nums[j]
                i+=1
        #i is index, we have to return size. So return (i+1)
        return i+1
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna