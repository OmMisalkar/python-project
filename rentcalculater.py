#input we need from the user
#total rent 
#total food  ordered for snacking 
#eletricity units spend 
#charge  per unit 
#persons living in room

#output 
#total amount  you've  to pat is

rent =int(input("Enter your hostel  rent =  "))
food =int(input("Enter  the  amount  of  food ordered =  "))
electricity_spend =  int(input("Enter the total of electricity spennd = "))
chrge_per_unit  = int(input("Enter the charge per unit = "))
persons = int(input("Enter the number of persons living in hostel ="))

total_bill =electricity_spend*chrge_per_unit
output =(food + rent + total_bill)
print("Each person will pay = ", output)

