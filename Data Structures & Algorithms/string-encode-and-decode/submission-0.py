class Solution:

    def encode(self, strs: List[str]) -> str:
        temp = ""
        for i in strs:
            length = len(i)
            temp += f"{length}#{i}"
        return temp

    def decode(self, s: str) -> List[str]:
        decode = []
        i = 0
        while(i<len(s)):

            j=i
            while(s[j]!="#"):
                j = j + 1

            length_stored_number = int(s[i:j])

            i = j+1

            decode.append(s[i:i+length_stored_number])

            i = i+length_stored_number
        return decode

