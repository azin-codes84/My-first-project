is_admin = False  
correct_password = 1234
password = int(input("password = "))

if not is_admin:
    print("User is not admin")
    if password == correct_password:
        print("Access Granted (with password)")
    else:
        print("Access Denied")
else:
    print("User is admin")
    print("Access Granted")