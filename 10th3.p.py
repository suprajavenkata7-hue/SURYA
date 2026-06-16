try:
    num=int(input("Enter a number:"))
    result=10/num
except valueerror:
     print("error:invalid input! please enter a valid number.")
except zeroDivisionerror:
    print("error:division by zero!")
else:
    print("result:",result)
