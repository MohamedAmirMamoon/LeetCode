class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # an anagram is a word which shares all the same chars as another word
        # return true if a string is an anagram of the original

        dic = defaultdict(int)

        if len(t) != len(s):
            return False


        for c in s:
            dic[c] += 1

        for c in t:
            print(c)
            if c in dic and dic[c] != 0:
                print('remove')
                dic[c] -= 1
            else:
                print('false')
                return False

        return True
            
