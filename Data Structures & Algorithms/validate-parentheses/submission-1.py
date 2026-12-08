class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        matching={
            '(':')',
            '[':']',
            '{':'}',
        }
        for char in s:
            if char in "([{":
                stack.append(char)
            else:
                if not stack or matching[stack.pop()]!=char:
                    return False
        return len(stack)==0