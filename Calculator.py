def calculator():
    print("welcome to the simple calculator!")

    num1=float(input("enter the first number:"))
    num2=float(input("enter the second number:"))
   
    while True:
        print("choose the operation you want to perform:")
        print("1. addition")
        print("2. subtraction")
        print("3. multiplication")
        print("4. division")
        print("5. exit")
        operation=input("enter the choice:")

        if operation=='1':
            print(num1+num2)
        elif operation=='2':
            print(num1-num2)
        elif operation=='3':
            print(num1*num2)
        elif operation=='4':
            print(num1/num2)
        elif operation=='5':
            print("exiting the calculator...")
            break
if __name__=="__main__":
<<<<<<< HEAD
    calculator()
    
=======
    calculator()
>>>>>>> 740c2abefa849c01e8fe099f9c4379dd1bb07566
