try:
    num1,num2 = eval(input("Enter two numbers separated by a coma:"))
    result = num1/num2
    print ("result is", result)

except ZeroDivisionError:
    print("Division by zero is an error!!")


except SyntaxError:
    print("Coma is missing,separate numbers using coma like this 1,2")

except:
    print("Wrong input")

else:
    print("no exceptions")
finally:
    print("This will execute no matter what")

