class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for s in strs:
            encoded += str(len(s)) + "#" + s

        return encoded

    def decode(self, s: str) -> List[str]:

        decoded = []
        i = 0
        while i < len(s):
            j = i

            # search for the separator:
            while s[j] != '#':
                j += 1

            length = int(s[i:j])

            start = j + 1
            end = start + length

            word = s[start : end]

            i = end

            
            decoded.append(word)

        return decoded
