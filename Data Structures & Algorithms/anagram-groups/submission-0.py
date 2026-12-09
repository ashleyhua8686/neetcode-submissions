class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = {"temp":["temp"]}
        for i in range(len(strs)):
            curr = strs[i]
            letters = list(curr)
            letters.sort()
            sort = "".join(letters)
            if sort in dictionary:
                dictionary[sort].append(curr)
            else:
                dictionary[sort] = [curr]
        dictionary.pop("temp")
        results = []
        for key in dictionary:
            results.append(dictionary[key])
        return results