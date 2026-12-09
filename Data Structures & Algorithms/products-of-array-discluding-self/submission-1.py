class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixes = []
        curr = 1
        for i in range(len(nums)):
            elem = nums[i]
            prefixes.append(curr)
            curr *= elem
        suffixes = []
        currback = 1
        for i in range(len(nums)):
            curr_ind = len(nums) - 1 - i
            suffixes.append(currback)
            currback = currback * nums[curr_ind]
        
        result = []
        for i in range(len(nums)):
            result.append(prefixes[i] * suffixes[len(nums) - 1 - i])
        return result
