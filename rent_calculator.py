#   Simple Rent Calculator Cmd line Program
#  Inputs : Total (Rent amt, Food and drinks amt, Electriciyt uni consumed,
#                  Charge per unit , Total members in room/flat)
#  Output : Amount Payable By Each Member 

rent = int(input("Enter Total Rent amount of the Month = "))
food = int(input("Enter Total Food and Beverages amount = "))
elctricity = int(input("Enter Total electricity unit consumed = "))
charge = int(input("Enter Charge per unit = "))
members = int(input("Enter the number of Members = "))
while members < 1:
    print("Enter valid poitive value for members. ")
    members = int(input("Enter the number of Members = "))

total_electricity_bill = elctricity*charge

output = ( rent + food + total_electricity_bill ) / members
print('---------------------------------------------------')
print(f'Amount Payable By Each : {output}')