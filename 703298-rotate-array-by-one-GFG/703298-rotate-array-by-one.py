class Solution:
    def rotate(self, arr: list[int]) -> None:
        # code here
        n=len(arr)
        temp=arr[n-1]
        #Keep the loop in reverse order from (n-1) to 1st index 
        for i in range(n-1, 0, -1) :
            arr[i]=arr[i-1]
        arr[0]=temp
            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna