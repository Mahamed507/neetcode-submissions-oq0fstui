class Solution:
    def maxArea(self, heights: List[int]) -> int:

        if heights == None:
            return 0
    
        set_num = set()

        l , r = 0 , len(heights) - 1

        while l < r:

            find_min = min(heights[l] , heights[r])

            subtract = r - l

            mult = find_min * subtract
            set_num.add(mult)

            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1
            

        largest = max(set_num)

        return largest
        '''
        understand
        1. input - heights(int) array.
        2. output - returns a int. 
        ex:
        heights = [1, 5, 2, 4]
        index:    0  1  2  3

    Pick the bars at index 1 (value 5) and index 3 (value 4).

    Height: the smaller value is min(5, 4) = 4
    Width: the indices give 3 − 1 = 2
    Water: 4 × 2 = 8

        3. edge case - if heights is None. 
        4. core logic - two pointer. 

        plan
        1. check if heights is None, return 0.
        2. create a two pointer for heights. create a set.
        3. while loop (l < r), 
            find min = min(height[l] , height[r]).

            subtract = r - l.

            multply = min * subtract
            add the set.add(mulply)

            l+=1
            r-=1


        '''
        