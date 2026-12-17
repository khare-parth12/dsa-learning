# Leetcode 884

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack1 = []
        stack2 = []

        for c in s:
            if c >= 'a' and c <= 'z':
                stack1.append(c)               
            else:
                if stack1: stack1.pop()

        for c in t:
            if c >= 'a' and c <= 'z':
                stack2.append(c)     
            else:
                if stack2: stack2.pop()

        return True if stack1 == stack2 else False