class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        low = 0
        unique_element = 1
        high = 1
        n=len(nums)
        while(high<n):
            if(nums[high]==nums[high-1]):
                high+=1
                continue
            nums[low+1]=nums[high]
            low+=1
            high+=1
            unique_element+=1
        return unique_element

        



        