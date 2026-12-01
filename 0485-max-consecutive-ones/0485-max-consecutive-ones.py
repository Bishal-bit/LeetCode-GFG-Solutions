class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count=0
        maxi=float('-inf')
        for it in nums :
            #If it==1 then increment count otherwise, make count=0
            if it==1 : count+=1
            else : count=0
            #Update maxi
            maxi=max(maxi, count)
        #If maxi was never updated then return 0
        if maxi==float('-inf') : return 0
        #Return maxi
        return maxi
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna