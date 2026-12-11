class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st = []
        for i in tokens:
            if i == "+":
                st.append(st.pop()+st.pop())
            elif i == "-":
                first,second = st.pop(),st.pop()
                st.append(int(second-first))
            elif i == "/":
                first,second = st.pop(),st.pop()
                st.append(int(second/first))
            elif i == "*":
                st.append(st.pop()*st.pop())
            else:
                st.append(int(i))
        return(st[0])
            


        