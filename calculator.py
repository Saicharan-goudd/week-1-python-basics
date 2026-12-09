# Simple calculator for two numbers 
first = float(input("Enter the first number: ")) 
operator = input("Enter an operator (+, -, *, /): ") 
second = float(input("Enter the second number: ")) 
 
if operator == "+": 
    answer = first + second 
    print("Answer:", answer) 
elif operator == "-": 
    answer = first - second 
    print("Answer:", answer) 
elif operator == "*": 
    answer = first * second 
    print("Answer:", answer) 
elif operator == "/": 
    if second == 0: 
        print("Error: cannot divide by zero.") 
    else: 
        answer = first / second 
        print("Answer:", answer) 
else: 
    print("Error: choose +, -, * or /.") 