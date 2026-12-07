class Solution:
    def isValid(self, s: str) -> bool:
        # stack for ordering
        # dict for characters

        brackets = {")" : "(",
                    "]" : "[",
                    "}" : "{"}
        stack = []

        for c in s:
            if c not in brackets:
            # if c is not a closing character, add to stack
                stack.append(c)
            else:
            # c is closing
            # check if recent closing character has a opening, if different 
                if not stack:
                    return False
                else:
                    popped = stack.pop()
                    if popped != brackets[c]:
                        return False
            
        if not stack:
            return True
        
        return False