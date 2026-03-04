salary=int(input("Enter the salary"))
if(salary<=150000):
    print("Zero Tax")
elif(salary>150000 or salary<=300000):
    tax=salary*(10/100)
elif(salary>300000 or salary<=500000):
    tax=salary*(20/100)
print("Your tax is :",tax)
print("Your salery after tax is :",salary-tax)
