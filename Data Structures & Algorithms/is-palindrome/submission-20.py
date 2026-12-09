class Solution:
    def isPalindrome(self, s: str) -> bool:
        if s == "":
            return False

        left , right = 0 , len(s) - 1

        word = "".join(s)
        convert_word = word.lower()


        while(left < right):
            if (convert_word[left].isalnum() and convert_word[right].isalnum()):
                if(convert_word[left] == convert_word[right]):
                    left+=1
                    right-=1

                else:
                    return False

            elif (convert_word[left].isalnum() != True):
                left+=1

            elif(convert_word[right].isalnum() != True):
                right-=1

        return True

           

           

            

  

    
        