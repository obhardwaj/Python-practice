def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def prod(a,b):
    return a*b
def div(a,b):
    return a/b
def sqrt(a):
    return a**0.5


while True:
    print("*"*30)
    print("Welcome to My Calculator".center(30))
    print("Select an Option\n1. Add\n2. Sub\n3. Mul\n4. Div\n5. Sqrt\n6. Exit")
    print("*"*30)
    choice = int(input())
    num1 = int(input("Enter First number"))
    num2 = int(input("Enter Second number"))
    if choice==1:
        print(f"Sum of {num1} and {num2} = {add(num1,num2)}")
    elif choice==2:
        print(f"Difference of {num1} and {num2} = {sub(num1,num2)}")
    elif choice==3:
        print(f"Product of {num1} and {num2} = {prod(num1,num2)}")
    elif choice==4:
        print(f"Division of {num1} and {num2} = {div(num1,num2)}")
    elif choice==5:
        print(f"Square root of {num1} = {sqrt(num1)}")
    else:
        break
    
# --- IGNORE ---
#if choice==6:
    #try for a cube root function here