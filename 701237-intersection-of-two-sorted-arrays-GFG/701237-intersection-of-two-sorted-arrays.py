class Solution:
    def intersection(self, arr1, arr2):
        #code here
        result=[]
        i=j=0
        n1, n2= len(arr1), len(arr2)
        while i<n1 and j<n2 :
            #If a[i] is smaller then increment i
            if arr1[i]<arr2[j] : i+=1
            #If b[j] is smaller then increment j    
            elif arr2[j]<arr1[i] : j+=1
            #Both are equal
            else :
                #If empty result or result[-1]!=a[i] then append to result
                #Increment i,j
                if not len(result) or result[-1]!=arr1[i] : result.append(arr1[i])
                i+=1
                j+=1

        
        #Return result
        return result
    


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna