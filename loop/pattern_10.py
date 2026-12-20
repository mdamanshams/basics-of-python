p=1
for i in range(0,4):
    for j in range(0,7):
        if j>=5-i and j<=3+i:
            print(p, end=" ")
        elif i > 3 and (j == i - 3 or j == 9 - i):
            print(p, end=" ")
        else:
            print(" ", end=" ")

    print()
    p=1