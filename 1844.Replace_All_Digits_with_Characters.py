class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c, x):
            return chr(ord(c) + int(x))

        result = []
        for i in range(len(s)):
            if i % 2:
                result.append(shift(s[i-1], s[i]))
            else:
                result.append(s[i])
        
        return "".join(result)