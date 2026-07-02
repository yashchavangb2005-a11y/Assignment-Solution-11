def Reverse(No):
    Rev =0

    while(No>0):
        Digit =No%10
        Rev=(Rev*10) +Digit
        No =No//10

    return Rev

No = int(input("Enter A number :"))
Ans =Reverse(No)

print("Reverse Number Is:",Ans)