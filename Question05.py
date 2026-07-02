def checkpalindrome(No):
    Temp =No
    Rev =0

    while(No<0):
        Digit =No%10
        Rev =(Rev*10) +Digit

        No = No // 10

        if(Temp == Rev):
            return "This is palindrome"
        else:
            return "This Is Not Palindrome"

    No = int(input("Enter number:"))
    checkpalindrome(No)