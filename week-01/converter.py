print("===Multi-Unit CLI Converter===")
print("1. USD to NPR")
print("2. Celsius to Fahrenheit")
print("3. Kilometers to Miles")

choise = input("Chose an option (1, 2, or 3): ")
value =float(input("Enter the valie to convert:"))

if choise =="1":
    resulte = value *135.50
    print(f"${value} USD = Rs. {resulte:.2f} NPR")
elif choise =="2":
    result=(value*9/5)+32
    print(f"{value}.C={result:.2f}.F")
elif choise=="3":
    result= value*0.621371
    print(f"{value} km= {result:.2f} miles")
else:
    print("invalid option! please run agian and chosose 1, 2, or 3.")


          