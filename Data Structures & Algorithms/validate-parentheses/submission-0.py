class Solution:
    def is_pair(self,open_bracket, closed_bracket):
        pair = open_bracket+closed_bracket
        return pair in ["{}","[]","()"]


    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in ['{', '[', '(']:
                stack.append(c)
            elif not stack or not self.is_pair(stack.pop(),c):
                return False
        return not stack
                