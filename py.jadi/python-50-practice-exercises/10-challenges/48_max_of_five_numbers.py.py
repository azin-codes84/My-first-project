max_num = 0

for i in range(1, 6):
    x = int(input("Enter number: "))
    if x > max_num:
        max_num = x

print("Max is:", max_num)