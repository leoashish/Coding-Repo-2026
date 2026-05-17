

class Solution:
    def decodeString(self, s: str) -> str:
        n = len(s)
        current_string = ""
        st = []
        num =0

        for i in range(n):
            ch = s[i]
            
            if ch.isdigit():
                num = num*10 + int(ch)
            
            if ch.isalpha():
                current_string += ch

            if ch == '[':
                st.append((num, current_string))
                num =0
                current_string = ""
            
            if ch == "]":
                last_count, last_string = st.pop()
                current_string = last_string + \
                current_string * last_count
                

        
        return current_string
            
print(Solution().decodeString("3[a]2[bc]"))
                



                

                
                