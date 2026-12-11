class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack = []
        yack = []
        for i in s:
            # if stack:
                if i != '#':
                    stack.append(i)
                elif stack:
                    stack.pop()
            # else:
            #     if i!= '#':
            #         stack.append(i)
        for j in t:
            # if yack:
                if j != '#':
                    yack.append(j)
                elif yack:
                    yack.pop()
            # else:
            #     if j != '#':
            #         yack.append(j)
        return stack==yack