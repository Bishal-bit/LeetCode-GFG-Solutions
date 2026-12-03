class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        freq={}
        presum=count=0
        freq[0]=1   #If single element equals to k then it would be used. For that freq[0]=1
        for it in nums :
            presum+=it
            #(presum-k)+k=presum 
            #If presum-k exists then k also exists.
            if presum-k in freq : count+=freq[presum-k]
            #Pass presum to map
            freq[presum]=freq.get(presum, 0) + 1
        #Return count
        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna