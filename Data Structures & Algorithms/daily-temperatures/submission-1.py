class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        nge=[0]*len(temperatures)
        for i in reversed(range(len(temperatures))):
            while stack and temperatures[stack[-1]]<=temperatures[i]:
                stack.pop()
            if stack:
                nge[i]=stack[-1]-i
            stack.append(i)
        return nge



        