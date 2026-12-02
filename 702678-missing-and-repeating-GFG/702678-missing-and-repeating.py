class Solution:
    def findTwoElement(self, arr):
        # code here
        n=len(arr)
        s=n*(n+1)//2            #Expected sum of elements
        s2=n*(n+1)*(2*n+1)//6   #Expected sum of square of elements
        sa=sum(arr)                     #Actual sum of elements
        s2a=sum(it*it for it in arr)   #Actual sum of square of elements
        a=sa-s              #a=actual sum-expected sum
        b=(s2a-s2)//a       #b=(actual sum-expected sum)//a
        #Missing=(a+b)//2
        #Repeating=(b-a)//2
        return [(a+b)//2, (b-a)//2]     
            



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna