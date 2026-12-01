class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m, n= len(matrix), len(matrix[0])
        top= left= 0
        bottom, right= m-1, n-1
        ans=[]
        while top<=bottom and left<=right :
            for i in range(left, right+1) :
                ans.append(matrix[top][i])
            top+=1
            for i in range(top, bottom+1) :
                ans.append(matrix[i][right])
            right-=1
            if top<=bottom :
                for i in range(right, left-1, -1) :
                    ans.append(matrix[bottom][i])
                bottom-=1
            if left<=right :
                for i in range(bottom, top-1, -1) :
                    ans.append(matrix[i][left])
                left+=1
        return ans
                

            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna