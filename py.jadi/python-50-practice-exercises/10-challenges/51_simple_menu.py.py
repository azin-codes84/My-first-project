while True:
    print("1. Say Hello\n2. Say Bye\n3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        print("Hello")

    elif choice == "2":
        print("Bye")

    elif choice == "3":
        break

    else:
        print("Invalid choice")