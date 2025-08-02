print("Welcome To Calculator")
num1=float(input("Enter first number:"))
num2=float(input("Enter second number:"))
opretion=input("Enter Your Opretion:" )
if opretion == "add":
    print(num1+num2)
elif opretion == "sub":
    print(num1-num2)
elif opretion == "mul":
    print(num1*num2)
elif opretion == "div":
    print(num1/num2)
elif opretion == "modulous":
    print(num1%num2)
else:
    print("Enter Valide opretion")
