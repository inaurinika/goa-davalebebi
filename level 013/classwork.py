# N1
h = int(input("Please enter number: "))

for i in range(h, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()



# N2
for i in range(1, h + 1):

    for j in range(1, h - i + 1): print(" ", end="")
    for j in range(1, i + 1): print(j, end="")
    for j in range(i - 1, 0, -1): print(j, end="")

    print()



# N3
h = int(input("Please Enter h: "))
for i in range(1, h + 1):
    for j in range(1, i + 1):
        if j == 1 or j== i or i == h:
            print("*", end="")
        else:
            print(" " , end="")
            print()







# N4

h = int(input("Please Enter h: "))
for i in range(1, h + 1):
 print(" " * (h - i) , end="")
 print("*" * (2 * i - 1))