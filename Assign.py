num1= int(input("Enter the first number"))
num2= int(input("Enter the Second number"))
symbol = input("Enter just one of the operations (+, -, /, *)")

if symbol == "+":
    print(num1+num2)
elif symbol == "-":
    print (num1-num2)
elif symbol == "/":
    print (float(num1/num2))
elif symbol == "*":
    print (num1*num2)
elif num2==0:
    print ("Error!!!")
else:
    print("invalid")
