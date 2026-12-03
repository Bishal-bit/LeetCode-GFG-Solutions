class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        if not nums : return 0
        #Use feq to store frequencies
        freq={}
        for it in nums :
            freq[it]=freq.get(it, 0)+1
        #Maxi is for storing the max frequency 
        maxi=max(freq.values())
        ans=0
        #If value matches with maxi then add value to ans
        for key, value in freq.items() :
            if value==maxi : ans+=value
        #Return ans
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna