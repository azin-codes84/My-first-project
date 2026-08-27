score = int(input("Enter your score (0-20): "))

if score < 0 or score > 20:
    print("Invalid score! Please enter a score between 0 and 20.")
elif score >= 10:
    print("Passed")
else:
    print("Failed")