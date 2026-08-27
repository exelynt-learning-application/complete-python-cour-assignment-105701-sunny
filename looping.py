rows = int(input("Enter the number of rows: "))

print("\n1. Right Triangle Pattern")

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()


print("\n2. Inverted Right Triangle Pattern")

for i in range(rows, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


print("\n3. Pyramid Pattern")

for i in range(1, rows + 1):
    for space in range(rows - i):
        print(" ", end="")
    
    for star in range(2 * i - 1):
        print("*", end="")
    
    print()


print("\n4. Square Pattern")

for i in range(rows):
    for j in range(rows):
        print("*", end=" ")
    print()
  
