class Solution:
    
    @staticmethod
    def hasDuplicate(nums):
        seen = set()

        for n in nums:
            if n in seen:
                return True
            seen.add(n)

        return False


nums = [1,2,3,3]
print(Solution.hasDuplicate(nums))