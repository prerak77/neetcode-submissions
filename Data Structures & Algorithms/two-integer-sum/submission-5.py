class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        unique_set = set(nums)
        
        hashset = {}

        for i in unique_set :
            hashset[i] = []

        for j in range(len(nums)):
            hashset[nums[j]].append(j)

        print(hashset)

        for k in nums:
            diff = target-k
            if diff in nums and diff != k :
                return [hashset[k][0],hashset[diff][0]]
            elif diff in nums and diff == k and len(hashset[k])>1 :
                return hashset[k]
