class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        #if len(s1) > len(s2):
            #return False
        for i in range(0, len(s2) - len(s1) + 1):
            j = i + len(s1)

            sub_s = s2[i : j]
            if sorted(s1) == sorted(sub_s):
                return True

        return False