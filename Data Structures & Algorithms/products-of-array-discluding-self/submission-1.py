class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        postfix = []

        prev = 1
        for i in range(len(nums)):
            if i == 0:
                prefix.append(prev)
            else:
                prev *= nums[i-1]
                prefix.append(prev)
                
        post = 1
        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                postfix.append(post)
            else:
                post *=nums[i+1]
                postfix.append(post)

        rev_postfix = []
        for i in range(len(postfix)-1,-1,-1):
            rev_postfix.append(postfix[i])

        final_list = []
        for i in range(len(rev_postfix)):
            final_list.append(prefix[i]*rev_postfix[i])
        
        return final_list

