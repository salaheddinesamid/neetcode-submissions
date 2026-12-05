class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        p = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        for c in s:
            if c == '(' or c == '[' or c == '{':
                stack.append(c)

            else:
                if not stack or stack.pop() != p[c]:
                    return False

        return len(stack) == 0