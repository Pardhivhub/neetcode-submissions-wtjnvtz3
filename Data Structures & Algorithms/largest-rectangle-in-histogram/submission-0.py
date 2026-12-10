class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n=len(heights)
        nse=[n]*n
        pse=[-1]*n
        stack=[]
        for i in range(n):
            while stack and heights[stack[-1]]>=heights[i]:
                stack.pop()
            pse[i]=stack[-1] if stack else -1
            stack.append(i)
        stack.clear()
        for i in reversed(range(n)):
            while stack and heights[stack[-1]]>=heights[i]:
                stack.pop()
            nse[i]=stack[-1] if stack else n
            stack.append(i)
        largest=0
        for i in range(n):
            width = nse[i]-pse[i]-1
            area = heights[i]*width
            largest=max(largest,area)
        return largest

        
        
            