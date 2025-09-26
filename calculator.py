operator = input("enter your operator (+,-,*,/): ")
num1 = float (input("enter your !st number: "))
num2 = float(input("enter your 2nd number: "))
if operator not in ["+", "-", "*", "/"]:
    print("Invalid operator!")

if operator == "+":
    print(round(num1 + num2))
elif operator == "-": 
    print(round(num1 - num2))
elif operator == "*":
    print(round(num1 * num2))      
elif operator == "/":
    print(round(num1 / num2))
    
   