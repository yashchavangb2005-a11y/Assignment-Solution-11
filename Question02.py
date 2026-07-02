def CountDigits(No):
    count= 0

    while(No>0):
        No=No//10
        count=count+1

    return count

No =int(input("Enter A number :"))
Ans =CountDigits(No)
print("count of digits is :",Ans)