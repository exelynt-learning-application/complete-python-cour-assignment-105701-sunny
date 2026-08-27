rows = int(input("Enter the number of rows: "))

number = 1
count = 0
total_sum = 0

print("\nFloyd's Triangle:")

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(number, end=" ")
        
        count += 1
        total_sum += number
        number += 1
    
    print()

print("\nTotal numbers displayed:", count)
print("Sum of all numbers:", total_sum)
