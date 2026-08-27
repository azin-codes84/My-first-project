items = []

while True:
    print("1. Add\n2. Remove\n3. Show\n4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        item = input("Enter item: ")
        items.append(item)

    elif choice == "2":
        item = input("Enter item: ")
        items.remove(item)

    elif choice == "3":
        print(items)

    elif choice == "4":
        break