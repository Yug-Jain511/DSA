class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        need = 0
        stack = []
        for i in s:
            if i == '(':
                stack.append(i)
            else:
                if not stack:
                    need+=1
                else:
                    top = stack.pop()
        return len(stack)+need
        