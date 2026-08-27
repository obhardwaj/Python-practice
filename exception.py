try:
    a=int(input("Enter a number: "))
    b=int(input("Enter another number: "))
    print(a/b)
    
except ZeroDivisionError:
    print("You cannot divide a number by zero.")
    
except ValueError:
    print("Invalid input. Please enter numeric values only.")
    
except Exception:
    print("Contact Admin")