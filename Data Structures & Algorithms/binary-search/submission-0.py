class Solution:


    @staticmethod
    def search(num,t):
        l  =0
        r = len(num) -1

        while l <= r :
            mid =  (l + r )//2
            if num[mid] == t:
                return mid
            elif num[mid] < t:
                 l = mid + 1
            else :
                r = mid - 1

        return -1


print(Solution.search([-1,0,4,6,8,9,10],9))

        
