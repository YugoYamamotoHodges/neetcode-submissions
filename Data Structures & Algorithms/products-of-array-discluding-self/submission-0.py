class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #all values less than or greater than the indexed num
        import math
        out=[]
        for i in range (0,len(nums)):
            temp = nums.copy()
            val = temp.pop(i)
            product = math.prod(temp)
            out.append(product)
        return out