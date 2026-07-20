class Solution:
    @staticmethod
    def isPalindrome(s):
        

        l1 = []
        s = s.lower()
        
       
        for i in s :
            if i.isalnum():
               l1.append(i)
               
        temp = len(l1)
        print(l1)

        if temp % 2 == 0:
            n = int(temp / 2 )
            front = l1[:n]
            rear = l1[n:]
           # print(front)
            ##print(rear)

            rear2 = rear[::-1]
           # print(rear2)
            
        else:
            n = int(temp / 2 )
            front = l1[:n]
            rear = l1[n:]
            rear = rear[1:]
           ## print(front)
            rear2 = rear[::-1]
           # print(rear2)


        return front == rear2
    



print(Solution.isPalindrome("0p"))
