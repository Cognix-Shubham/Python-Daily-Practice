# Q10. Butterfly pattern

n = int(input("Enter number of rows: "))

for i in range(1, n + 1):

    for j in range(i):
        print("*", end=" ")

    for space in range(2 * (n - i)):
        print(" ", end=" ")

    for j in range(i):
        print("*", end=" ")

    print()

for i in range(n, 0, -1):

    for j in range(i):
        print("*", end=" ")

    for space in range(2 * (n - i)):
        print(" ", end=" ")

    for j in range(i):
        print("*", end=" ")

    print()

#EXPLANATION............
#First outer loop creates the upper half.
#Second outer loop creates the lower half.
#First inner loop prints left-side stars.
#Second inner loop prints middle spaces.
#Third inner loop prints right-side stars.
