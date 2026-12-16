class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        if numbers == None:
            return []

        lst = []

        l, r = 0 , len(numbers) - 1

        while l < r:
            if numbers[l] + numbers[r] == target:
                lst.append(l+1)
                lst.append(r+1)
                break

            elif numbers[l] + numbers[r] > target:
                r-=1

            elif numbers[l] + numbers[r] < target:
                l+=1

        return lst

            
        '''
        understand 
        1. input - nums(list of int) and target(int).
        2. output - return two index+1 in the array.
        3. edge case - if numbers is none.
        4. core logic - two pointer.

        plan
        1. if numbers is NOne. , return empty list.
        2. create a empty list to return later.
        3. create two pointer left and right. 
        4. use while loop (left < right),
                IF n[left] + n[R] > target,
                     decremenet my R.

                elif n[l] + n[r] < target,
                      increment the l by one.

                else,
                 append the new list of the index and add by one. 


            retunr list.
        '''