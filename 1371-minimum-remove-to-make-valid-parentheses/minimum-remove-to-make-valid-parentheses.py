class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = []
        remove = set()

        for i in range(len(s)):
            if s[i] == ')':
                if stack:
                    stack.pop()
                else:
                    remove.add(i)
            elif s[i] == '(':
                stack.append(i)

        for i in stack:
            remove.add(i)

        result = []

        for i in range(len(s)):
            if i not in remove:
                result.append(s[i])
        return ''.join(result)


