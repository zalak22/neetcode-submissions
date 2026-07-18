class Solution:
    
    @staticmethod
    def topKFrequent(nums,k):
    
        freq = {}
        l = len(nums)
        
        for i in range(0,l):
            if nums[i] not in freq:
                freq[nums[i]] = 1
            else:
                freq[nums[i]] += 1


        sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse = True)
        
        result = []
        for i in range(k):

            result.append(sorted_freq[i][0])
        

        return result



#ans 
print(Solution.topKFrequent([7,7,3,3,3,],1))
