class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mp={}       #Declare map
        #Treverse through the list
        for i, it in enumerate(nums) :
            #Remain= difference b/w current element it and our target
            remain=target-it
            #If remain is there in map then return it's index, rem's index
            if remain in mp : return [i, mp[remain]]
            #Store mp[it]=i
            mp[it]=i
        return [-1,-1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna