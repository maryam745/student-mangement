# user input number
# choose operation
# while loop another calculation
# + - * / **
#modules 


from operations import add,subtract,multiplication,division,exponentiation
choice="y"

while choice.lower()=='y':
    num1=int(input("Enter number 1: "))
    num2=int(input("Enter number 2: "))

    op=input("Enter operator: \n+\n-\n*\n/\n**\n")

    if op=="+":
        print(f"Sum of {num1} and {num2}= {add(num1,num2)}")
    elif op=="-":
        print(f"Differnce of {num1} and {num2}= {subtract(num1,num2)}")
    elif op=="*":
        print(f"Multiplication of {num1} and {num2}= {multiplication(num1,num2)}")
    elif op=="/":
        print(f"Division of {num1} and {num2}= {division(num1,num2)}")
    elif op=="**":
        print(f"Exponentiation of {num1} with raise to power {num2}= {exponentiation(num1,num2)}")
    else:
        print("Invalid operator")

    choice=input("DO you want to continue (y/n): ")
