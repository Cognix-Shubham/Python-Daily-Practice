# Q. Floyd's triangle

n = int(input("Enter number of rows: "))

num = 1

for i in range(1, n + 1):

    for j in range(i):
        print(num, end=" ")
        num += 1

    print()

#num = 1 starts the sequence.
#Outer loop controls rows.
#Inner loop prints the required number of values.
#num += 1 increases the number after every print.
