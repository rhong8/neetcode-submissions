class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        anagram_table = defaultdict(list)
        #strategy convert them to character counts

        for s in strs:
            char_count = [0] * 26
            for c in s:
                char_count[ord(c) - ord('a')] += 1
            anagram_table[tuple(char_count)].append(s)
        

        return list(anagram_table.values())
