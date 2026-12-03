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
            while s[j] != '#':
                j += 1

            s_length = int(s[i : j])

            start_s = j + 1
            end_s = start_s + s_length

            decoded.append(s[start_s : end_s])

            i = end_s

        return decoded

        # search for length
        # search for separator
