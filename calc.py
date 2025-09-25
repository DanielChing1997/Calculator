def main():
    while True:
        choice = input('''Would you like to add, subtract, multiply, or divide?
                        Press 1 to add
                        press 2 to subtract
                        press 3 to multiply
                        press 4 to divide
                        Press 5 to quit
                        Please enter your choice: ''')
        
    
        if choice == "1":
            add()
        elif choice == "2":
            subtract()
        elif choice == "3":
            multiply()
        elif choice == "4":
            divide()
        elif choice == "5":
            print("Thank you for using the calculator")
            break
        else:
            print("Please enter a valid choice") 
            
        
    
def add():
    a = int(input("Please enter your first number: "))
    b = int(input("Please enter your second number: "))
    sum = a + b
    print(f'The answer to {a} + {b} is {sum}')

def subtract():
    a = int(input("Please enter your first number: "))
    b = int(input("Please enter your second number: "))
    sum = a - b
    print(f'The answer to {a} - {b} is {sum}')

def multiply():
    a = int(input("Please enter your first number: "))
    b = int(input("Please enter your second number: "))
    sum = a * b
    print(f'The answer to {a} multiplied by {b} is {sum}')

def divide():
    a = int(input("please enter your first number: "))
    b = int(input("Please enter your second number: "))
    sum = a / b 
    print(f'The answer to {a} divided by {b} is {sum}')

main()