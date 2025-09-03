class solution:
    def is_palindrome(self,x:int) -> bool:
        new_x = str(x)
        l1 = []
        l2=[]
        for i in new_x:
            l1.append(i)

        for i in new_x[::-1]:
            l2.append(i)

        if(l1==l2):
            return True
        return False

result = solution()
number  = int(input("Enter the number: "))
print(result.is_palindrome(number))

