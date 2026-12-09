class Solution:
    def isPalindrome(self, s: str) -> bool:

        if s == "":
            return False

        word = "".join(s)
        lower_word = word.lower()

        left , right = 0 , len(lower_word) - 1

        while(left < right):
            if (lower_word[left].isalnum() and lower_word[right].isalnum()):
                if(lower_word[left] == lower_word[right]):
                    left+=1
                    right-=1

                else:
                    return False

            elif (lower_word[left].isalnum() != True):
                left+=1

            elif(lower_word[right].isalnum() != True):
                right-=1

        return True

            
        
      

                

             
            

        

        '''
        understand
        1.input - S(string)
        2. output- returns True if palidrome , else returns false.
        3. edge case - if s is an empty string
        4. core logic - two pointer , lower() , isalnum()
        plan
        1. if s is a empty String , return false
        2. create a two pointer called left and right
        3. create a empty varaible and join them and also lower case or uppercase, also its immudable to. 
        4. while(left < right),
             if s[left].isalnum and s[right].isalnum,
                  if s[left] == s[right],
                      then increment left
                      and decrement right
            else if (s[left] not equal to s[right]),
                       then return false
        '''
        