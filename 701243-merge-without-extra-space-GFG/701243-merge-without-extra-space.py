class Solution:
    def mergeArrays(self, a, b):
        # code here
        na, nb= len(a), len(b)
        #Target last elemnt of a and 0th element of b
        i, j= na-1, 0
        while i>=0 and j<nb :
            #Mismatch then do swap, update indices
            #Else break
            if a[i]>b[j] :
                a[i], b[j]=b[j], a[i]
                i-=1
                j+=1
            else : break
        #Do sort operation
        a.sort()
        b.sort()
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna