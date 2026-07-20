class Solution:
    @staticmethod
    def isAnagram(s: str, t: str) :

        if len(s) != len(t):
            return False
        count = {}
        for ch in  s:
            count[ch]  = count.get(ch,0) + 1
           # print(count)

        for ch in t:
            if ch not in count:
                return False
            
            count[ch] -= 1

            if count[ch] < 0:
                return False

        return True

print(Solution.isAnagram("fas","asf"))
