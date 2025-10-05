# Part 1: Login System
username = "admin"
password = "1234"
tries = 0

while tries < 3:
    user = input("Enter username: ")
    pw = input("Enter password: ")
    if user == username and pw == password:
        print("Login successful!\n")
        break
    else:
        print("Wrong username or password.")
        tries += 1

if tries == 3:
    print("Account locked.")
else:
    # Part 2: Prime Number Finder
    N = int(input("Enter a number N: "))
    print("Prime numbers between 2 and", N, "are:")

    for num in range(2, N + 1):
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num)
