try:
    Number= int(input("Enter a number:"))
    print("The number entered is",Number)

except ValueError as ex:
    print ("exception",ex)