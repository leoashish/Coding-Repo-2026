class Solution:
    def longest_valid_parentheses(self, s: str) -> int:
        st = [-1]  # stack with base index
        
        max_size = 0
        for i, ch in enumerate(s):
            if ch == '(':
                st.append(i)
            elif ch == ')' and len(st) > 0:
                st.pop()
                if st:
                    max_size = max(max_size, i - st[-1])
        
        return max_size


print(Solution().longest_valid_parentheses("())))"))
print(Solution().longest_valid_parentheses("((()()())"))
print(Solution().longest_valid_parentheses("()(()"))
print(Solution().longest_valid_parentheses("(()"))