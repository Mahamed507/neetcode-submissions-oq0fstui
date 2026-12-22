class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:                    # was <=
            mid = (left + right) // 2

            if nums[left] > nums[right]:
                if nums[mid] > nums[right]:
                    left = mid + 1             # was left + mid
                else:
                    right = mid                # was return nums[mid]

            elif nums[right] > nums[left]:     # was if
                if nums[mid] > nums[left]:
                    right = mid - 1
                else:
                    return nums[mid]

        return nums[left]                      # new