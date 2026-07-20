class Solution:
    @staticmethod
    def twoSum( nums: list[int], target: int):


        count = {}
        
        for n in range(len(nums)):
            for m in range(len(nums)):

                if m !=n:
                    s = nums[n] + nums[m]

                    if s not in count:
                     count[s] = []

                    count[s].append((n,m))


        ks = list(count.keys())
        vals = list(count.values())

        

        for i in range(len(ks)):
            if target == ks[i]:
                ans = i
                
        return sorted(vals[ans][0])
        
             

Solution.twoSum([5,5],10)
