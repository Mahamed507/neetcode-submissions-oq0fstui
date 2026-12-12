class Solution:
    def isPalindrome(self, s: str) -> bool:

        if s == "":
            return False


        word = "".join(s)
        words = word.lower()

        left , right = 0 , len(words) - 1

        while(left < right):
            if(words[left].isalnum() and words[right].isalnum()):
                if(words[left] == words[right]):
                    left+=1
                    right-=1

                else:
                    return False
            elif (words[left].isalnum() != True):
                left+=1

            elif(words[right].isalnum() != True):
                right-=1


        return True
       

        
        