print("Hello World")

for i in range(0,6):
    print(i)
age = 20
if age >= 18:
    print("You can Drive")
else:
    print("You cannot Drive. Your Age is less than 18")

print("Hello Deepak Singh Negi")

n = 10

for i in range(0,n):
    for j in range(0,n):
        if(i == 0 or i == n-1):
            print(" * ", end=" ")
        else:
            if(j == 0 or j == n-1):
                print(" * ", end=" ")
            else:
                print("   ", end=" ")
    print("\n")