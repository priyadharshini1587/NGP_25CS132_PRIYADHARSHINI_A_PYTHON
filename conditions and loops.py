# Check if a number is even or odd

num = 56
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# Find the grade based on marks

marks = 54
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")    

# Print numbers from 1 to 5

for i in range(1, 6):
    print(i)    

# Print a right triangle

rows = 5
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()    

# Print numbers from 1 to 5

count = 1
while count <= 5:
    print(count)
    count += 1
