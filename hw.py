# service order system
name=input("Enter your name:")
area=input("enter your area")
hours=int(input("enter your required hours:"))

phone_no=input("enter your phone no:")
name=name.strip()
area=area.strip()
phone_no=phone_no.replace("-","")
if phone_no.isdigit() and len(phone_no)==11 and phone_no.startswith("03"):
    print("valid phone no")
else:
    print("invalid phone no")
print("\nEnter Your choice:")
print("1 for AC service technition ,charges=1000 and additional charges 800 ")
print("2 for AC carpenter ,charges=1200 and additional charges 800 ")
print("3 for AC Electrition ,charges=1500 and additional charges 900 ")
choice=int(input("enter your selected choice:"))
if hours<1:
    print("nvalid hours")
elif choice==1:
    additional_hours=hours-1
    bill=1000+additional_hours*800
elif choice==2:
    additional_hours=hours-1
    bill=1200+additional_hours*800
elif choice==3:
    additional_hours=hours-1
    bill=1500+additional_hours*900
else:
    print("invalid")
if hours>=1 and choice in (1,2,3):   
    dash="="
    for i in range(50):
        print(dash,end="")
    print()
    print("thank you connecting XYZ Company...")
    print("Our Representative will arrive soon...")
    print(f"Your Phone no is:{phone_no}")
    print(f"Your Total payable bill is: {bill}")
    for i in range(50):
        print(dash,end="")
    print()