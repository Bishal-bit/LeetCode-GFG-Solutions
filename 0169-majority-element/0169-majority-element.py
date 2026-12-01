class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count, n= 0, len(nums)
        for it in nums :
            #If not count then reinitialize el as it and reinitialize count as 1
            if not count : 
                el=it
                count=1
            #If it is same as el then increment count else decrement count
            elif it==el : count+=1
            else : count-=1
        #count=0, if count>n/2 then return el
        count=0
        for it in nums :
            if it==el : count+=1
        if count>n/2 : return el
        #Return -1
        return -1


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna