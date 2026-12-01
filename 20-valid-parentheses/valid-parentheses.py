class Solution:
    def isValid(self, s: str) -> bool:
        # ()

        closingPar = {')': '(', ']': '[', '}': '{'}

        # iterate throught the string when we see a closingPar
        # we iterate until we find the opening, if we do then we delete

        stack = []
        for c in s:
            if c in closingPar:
                if stack and stack[-1] == closingPar[c]:
                    del stack[-1]
                else:
                    return False

            else:
                stack.append(c)
        
    
        return True if not stack else False

            
