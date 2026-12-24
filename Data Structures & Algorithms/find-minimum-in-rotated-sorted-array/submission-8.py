class Solution:
    def findMin(self, nums: List[int]) -> int:
        l , r = 0 , len(nums) - 1


        while l < r:
            mid = (l + r) // 2

            if nums[mid] > nums[r]:
                l = mid + 1

            elif nums[mid] < nums[r]:
                r = mid


        return nums[r]
        '''
        understand
        1. input - nums(list of int)
        2. output - returns the lowest element in the array.
        3. edge case - if nums is null
        4. core logic - use a BS 

        plan
        1. create a two pointer for left and right.
        2. while l < r,
             find the middle. 
             then check if nums[mid] > nums[r].
                             then move the left side.

                        elif nums[mid] < nums[r],
                               then r = mid


        3. return nums[r]


                        

                        
                
        '''
        
        