class Solution:
    def frequencySort(self, s: str) -> str:
        freq={}
        #Pass elements to freq
        for it in s :
            freq[it]=freq.get(it, 0)+1
        #Sort based on values in descending order
        freq1=dict(sorted(freq.items(), key=lambda item : item[1] , reverse=True))
        ans=""
        #Add keys based on frequency to string ans
        for key, value in freq1.items() :
            ans+=value * key
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna