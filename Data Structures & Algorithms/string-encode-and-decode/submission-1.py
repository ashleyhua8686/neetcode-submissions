class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for string in strs:
            length = len(string)
            encoded += str(length)
            encoded += ("#")
            encoded += (string)
        print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        strs = []
        counter = 0
        while counter < len(s):
            length = ""
            if (s[counter + 1] == "#"):
                length = s[counter]
                counter += 2
            else:
                while (s[counter] != "#"):
                    length += s[counter]
                    counter += 1
                counter += 1
            print(length)
            curr = ""
            for i in range(int(length)):
                curr += str(s[counter])
                counter += 1
            strs.append(curr)
        return strs