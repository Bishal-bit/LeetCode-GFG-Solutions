class Solution:
    def leaders(self, arr):
        # code here
        n= len(arr)
        temp= arr[n-1]  #Store the last element as it's a leader
        ans=[]
        #Traverse from (n-1) to 0
        for i in range(n-1, -1, -1) :
            #If arr[i]>=temp i.e. leader arrived then store it to temp,
            #Append arr[i] to ans
            if arr[i]>=temp :
                temp=arr[i]
                ans.append(arr[i])
        #Reverse the ans
        ans.reverse()
        return ans
            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna