##inputs required

print("-------------------------------------------------------")
print("-------------------------------------------------------")
print("                Rent Calculator                        ")
print("-------------------------------------------------------")

#total rent
rent=int(input("Enter your hostel/flat rent: "))
#total amount of food ordered
food=int(input("Enter amount of Food ordered: "))
#Electricity units spend
electricity_spent=int(input("Enter total electricity spent: "))
#charge per unit
charger_per_unit=int(input("Enter the charge per unit: "))
#total people living in room/flat
total_people=int(input("Enter the total people sharing room/flat: "))

##electricity_bill
electricity_bill=electricity_spent*charger_per_unit

##total bill
total_bill=(rent+food+electricity_bill)//total_people

##output
#total amount to pay

print("Total rent Per Person:-",total_bill)
print("-------------------------------------------------------")
print("-------------------------------------------------------")


