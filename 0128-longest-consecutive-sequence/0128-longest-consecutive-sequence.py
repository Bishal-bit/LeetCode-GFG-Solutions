class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        st=set()
        #Pass elements to set to do search operation
        for it in nums :
            st.add(it)
        maxi=0
        for it in st :
            count=1
            #If it's prev element i.e. (it-1) is not there then only we can go for it
            if (it-1) in st : continue
            a=it
            #If (a+1) exists in set then increment count and increment a.
            while (a+1) in st : 
                count+=1
                a+=1
            #Update maxi
            maxi=max(maxi, count)
        #Return maxi
        return maxi
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna