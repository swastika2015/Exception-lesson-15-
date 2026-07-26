valid = False
while not valid:
    try:
        n = input("Enter a number:")

        while n%2 == 0:
            print("Bye")

        valid = True
    except ValueError:
       print("Invalid")