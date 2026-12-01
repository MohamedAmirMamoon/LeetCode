class Solution:
    def isPalindrome(self, s: str) -> bool:
        # aside from cases and removing non alphanumeric chars 
        # it reads teh same forward and backward

        left, right = 0, len(s) - 1
        newS = s.lower()

    

        while left < right:
            if not newS[right].isalnum():
                right -= 1
                continue
            if not newS[left].isalnum():
                left += 1
                continue

            
            if newS[right] != newS[left]:
                print('left and right: ', newS[left], ' ',newS[right])
                return False
            
            left += 1
            right -= 1

        

        return True

        

        