class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        for ch in s:
            if ch=='(' or ch=='[' or ch=='{':
                st.append(ch)
            elif not st:
                return False
            else:
                match ch:
                    case ')':
                        if st.pop()!='(':
                            return False
                    case ']':
                        if st.pop()!='[':
                            return False
                    case '}':
                        if st.pop()!='{':
                            return False
        if len(st)!=0: return False
        return True
                
        