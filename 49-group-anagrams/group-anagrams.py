class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
       # group strings together by anagram 

       # each set(default dict) of a string is added to a dictionary with a list

        group = defaultdict(list)
        for s in strs:
            item = tuple(sorted(s))
            group[item].append(s)

        return list(group.values())
        
    