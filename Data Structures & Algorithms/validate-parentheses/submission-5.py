class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        
        stack = []

        for i in range(len(s)):
            c = s[i]
            if c in ["(", "[", "{"]:
                stack.insert(0, c)
            else:
                if len(stack) == 0:
                    return False
                val = stack.pop(0)
                if c == ")":
                    if val != "(":
                        print(1)
                        return False
                elif c == "]":
                    if val != "[":
                        print(2)
                        return False
                else:
                    if val != "{":
                        print(3)
                        return False
                    
        return len(stack) == 0