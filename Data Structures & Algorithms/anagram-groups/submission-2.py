class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for word in strs:
            count = [0] * 26
            for c in word:
                count[ord(c) - ord("a")] += 1
            key = tuple(count)
            if key not in dic:
                dic[key] = []
            dic[key].append(word)
        return list(dic.values())