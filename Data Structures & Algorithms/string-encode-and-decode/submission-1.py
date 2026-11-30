class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        
        for s in strs:
            encoded += str(len(s)) + '#' + s

        return encoded
    def decode(self, s: str) -> List[str]:

        result = []
        index = 0

        while index < len(s):
            j = index

            while s[j] != '#':
                j += 1

            s_length = int(s[index:j])

            start = j + 1
            end = start + s_length

            result.append(s[start : end])
            index = end

        return result
