class Solution:
    def getSecondLargest(self, arr):
        # code here
        large=slarge=float('-inf')
        for it in arr :
            #If it>large then update slarge as large and large as it
            if it>large : 
                slarge=large
                large=it
            #If slarge<it<large then only update slarge as it
            elif slarge<it<large :
                slarge=it
        #If slarge was never updated then return -1
        if slarge==float('-inf') : return -1
        #Return slarge
        return slarge

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna