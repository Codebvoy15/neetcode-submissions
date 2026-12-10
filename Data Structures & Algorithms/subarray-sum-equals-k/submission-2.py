class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        prefix_count = {0:1}
        curr_sum = 0
        answer = 0 
        # for i in range (len(nums)):
        #     sum = 0 

        #     for j in range (i,len(nums)):
        #         sum = sum + nums[j]
               
        #         if sum==k:
        #             answer+=1
        # return answer 

        for num in nums:
            curr_sum+=num

            required = curr_sum - k

            if required in prefix_count:
                answer=answer + prefix_count[required]
            
            prefix_count[curr_sum] = prefix_count.get(curr_sum, 0) + 1

        return answer

            

        
