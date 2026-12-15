class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        prefixnumber = 1
        for i in range(len(nums)):
            prefix.append(prefixnumber)
            prefixnumber *= nums[i]
        
        suffix = [1]*len(nums)
        suffixnumber = 1
        for j in range(len(nums) -1, -1, -1):
            suffix[j] = suffixnumber
            suffixnumber *= nums[j]
        
        final = []
        for k in range(len(nums)):
            final.append(prefix[k] * suffix[k])

        return final

            


            

        

                
            
