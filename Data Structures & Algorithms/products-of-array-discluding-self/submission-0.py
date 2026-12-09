class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        left_prod = [1]
        right_prod = [1]
        for i in range(1,len(nums)):
            left_prod.append(left_prod[i-1]*nums[i-1])
            right_prod.append(right_prod[i-1]*nums[-i])
        
        for i in range(len(nums)):
            result.append(left_prod[i] * right_prod[-i-1])
        
        return result