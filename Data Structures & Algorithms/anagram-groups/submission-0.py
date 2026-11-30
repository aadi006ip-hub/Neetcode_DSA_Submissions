from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)

        for s in strs:
            count = [0] * 26
            for char in s:
                count[ord(char) - ord('a')] += 1
                # CONVERT LIST TO AN IMMUTABLE TUPLE TO USE AS A DICTIONARY KEY 
            anagram_map[tuple(count)].append(s)

        return list(anagram_map.values())        