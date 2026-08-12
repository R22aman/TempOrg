import math
import random
import datetime
 
x = []
y = []
z = []
a = 0
b = 0
total = 0
 
 
def calc(a1,b1,c1,d1,e1,f1):
 
    print("Processing Employee Data")
 
    if a1 > 18:
 
        salary = b1*12
 
        if salary>500000:
            tax=salary*0.3
        else:
            tax=salary*0.1
 
        age = a1
 
        if age>30:
            bonus = salary*0.15
        else:
            bonus = salary*0.05
 
        net = salary-tax+bonus
 
        x.append(net)
        y.append(datetime.datetime.now())
 
        print("Employee Name:",c1)
        print("Salary:",salary)
        print("Bonus:",bonus)
        print("Tax:",tax)
        print("Net Salary:",net)
 
        if d1=="YES":
            print("Eligible")
        else:
            print("Not Eligible")
 
        if e1=="HR":
            print("Department HR")
 
        if e1=="Finance":
            print("Department Finance")
 
        if e1=="IT":
            print("Department IT")
 
        if e1=="Marketing":
            print("Department Marketing")
 
        if f1==1:
            print("Permanent")
 
        if f1==2:
            print("Contract")
 
        if f1==3:
            print("Intern")
 
        return net
 
    else:
        print("Invalid Employee")
        return 0
 
 
for i in range(10):
 
    name = input("Employee Name : ")
 
    age = int(input("Age : "))
 
    salary = float(input("Monthly Salary : "))
 
    department = input("Department : ")
 
    eligible = input("Promotion Eligible (YES/NO): ")
 
    empType = int(input("Type : "))
 
    r = calc(age,salary,name,eligible,department,empType)
 
    total = total+r
 
print("Done")
 
print(total)
 
print(x)
print(y)