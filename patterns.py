for i in range(1, 5):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
    
    
n= int(input("enter a number: "))
for row in range(1, n+1):
    for col in range(1, n+1):
        print('*', end=" ")
    print()
    
n= int(input("enter a number: "))
for row in range(1, n+1):
    for col in range(1, n+1):
        if col>=1 and col<=n-row+1:
            print('*', end=" ")
        else:
            print(' ', end=" ")
    print() 



n= int(input("enter a number: "))
for row in range(1, n+1):
    for col in range(1, n+1):
        if col>=row and col<=n-1:
            print('*', end=" ")
        else:
            print(' ', end=" ")
    print() 
    
    
n= int(input("enter a number: "))
for row in range(1, n+1):
    for col in range(1, 2*n+1):
        if col>=n-row+1 and col<=n+row-1:
            print('*', end=" ")
        else:
            print(' ', end=" ")
    print()
    
    
    
n= int(input("enter a number: "))
for row in range(1, n+1):
    for col in range(1, n+1):
        if row==1 or row==n or col==n-row+1:
            print('*', end=" ")
        else:
            print(' ', end=" ")
    print()
    
n= int(input("enter a number: "))
for row in range(1, n+1):
    for col in range(1, 2*n):
        if col>=n-row+1 and col<=n+row-1:
            print(' ', end=" ")
        else:
            print('*', end=" ")
    print()


# if row!=1 and col>n-row+2 and col<=n+row-2
n= int(input("enter a number: "))
for row in range(1, n+1):
    for col in range(1, 2*n):
        if row==1 or row==n or col==n-row+1 or col==n+row-1:
            print('*', end=" ")
        else:
            print(' ', end=" ")
    print()
    
n= int(input("enter a number: "))
for row in range(1, n+1):
    for col in range(1, 2*n):
        if col>=n-row+1 and col<=n+row-1:
            print('*', end=" ")
        else:
            print(' ', end=" ")
    print()