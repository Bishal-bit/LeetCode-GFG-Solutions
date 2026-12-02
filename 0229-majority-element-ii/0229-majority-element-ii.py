class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n=len(nums)
        freq={}         #Declare a map
        #Traverse through the list, pass elements to freq based on frequency
        for it in nums :
            freq[it]=freq.get(it, 0)+ 1
        ans=[]
        
        for key, value in freq.items() :
            #Store keys, having value > n/3
            if value>n/3 : ans.append(key)
        return ans



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna