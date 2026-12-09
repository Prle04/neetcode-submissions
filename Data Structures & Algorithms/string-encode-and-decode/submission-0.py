class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        buff = ""
        while i < len(s):
            if s[i] != '#':
                buff += s[i]
                i += 1
            else:
                i += 1
                result.append(s[i:i+int(buff)])
                i += int(buff)
                buff = ""
        return result
