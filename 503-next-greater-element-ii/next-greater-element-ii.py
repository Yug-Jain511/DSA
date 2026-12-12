class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        st = []
        res = [-1]*n
    
        for i in range(2*n-1,-1,-1):
            idx = i%n
            while(st and st[-1]<=nums[idx]):
                st.pop()
            if st:
                res[idx] = st[-1]
            st.append(nums[idx])
        
                
        return res

        