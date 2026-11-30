class Solution:
    def isValid(self, s: str) -> bool:
        close_to_open = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        stack = []

        for i in s:
            if i in close_to_open:
                if not stack:
                    return False
                top = stack.pop()
                if close_to_open[i] != top:
                    return False
            else:
                stack.append(i)
        if stack:
            return False
        return True