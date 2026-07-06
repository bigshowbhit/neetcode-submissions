class Solution:

    def encode(self, strs: List[str]) -> str:
        temp = ""
        for i in strs:
            length = len(i)
            temp += f"{length}#{i}"
        return temp

    def decode(self, s: str) -> List[str]:
        decode = []
        i=0

        while(i<len(s)):

            j=i
            while(s[j]!="#"):
                j += 1
            length_stored_value = s[i:j]
            actual_number = int(length_stored_value)

            i = j + 1

            decode.append(s[i:i+actual_number])

            i = i+actual_number
        return decode

