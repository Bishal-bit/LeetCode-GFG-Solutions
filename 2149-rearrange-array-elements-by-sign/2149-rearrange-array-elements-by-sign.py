class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        #pos for even, neg for odd indices
        pos, neg=0, 1
        ans=[0]*n
        for it in nums :
            #Store positive values to ans[pos], pos+=2
            if it>0 :
                ans[pos]=it
                pos+=2
            #Store negative values to ans[neg], neg+=2
            else :
                ans[neg]=it
                neg+=2
        return ans
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna