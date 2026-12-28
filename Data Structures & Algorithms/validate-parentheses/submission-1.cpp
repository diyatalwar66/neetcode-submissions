class Solution {
public:
    bool isValid(string s) {
        stack<char> st;
        for(auto ch : s){
            if(ch=='(' || ch=='[' || ch=='{') st.push(ch);
            else {
                if(!st.empty()){
                    switch(ch){
                        case ')': if(st.top() != '(') return false;
                        st.pop();
                        break;
                        case ']': if(st.top() != '[') return false;
                        st.pop();
                        break;
                        case '}': if(st.top() != '{') return false;
                        st.pop();
                        break;
                        default: break;
                    }
                } else return false;
            }
        }

        if(!st.empty()) return false;
        return true;
    }
};
