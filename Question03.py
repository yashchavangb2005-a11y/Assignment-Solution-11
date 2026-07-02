def SumDigits (No):
    sum =0

    while(No >0):
        Digit =No % 10
        sum =sum+Digit
        No=No//10

    return sum

No =int(input("Enter A number :"))
Ans =SumDigits(No)

print("Sum of digits is :",Ans)