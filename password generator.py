import random
import string
print("PASSWORD GENERATOR")
while True:
    length = int(input("Enter Password Length:"))
    print("Password Complexity")
    print("1. Easy(Letters Only)")
    print("2. Medium (Letters + Numbers)")
    print("3. Strong (Letters + Numbers + Symbols)")
    choice = input("Enter Your Choice (1/2/3):")
    if choice == "1":
        character = string.ascii_letters
    elif choice == "2":
        character = string.ascii_letters + string.digits
    elif choice == "3":
        character = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )
    else:
        print("Invalid Choice!")
        continue
    password = ""
    for i in range(length):
        password += random.choice(character)
    print("Generated Password")
    print(password)
    again = input("Generate Another Password? (yes/no):").lower()
    if again != "yes":
        break