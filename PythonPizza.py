print("Welcome to Python Pizza Deliveries!")
size = input("What pizza do u want? S, M or L: ")
pepperoni = input("Do u want pepperoni? Y or N: ")
extra_cheese = input("Do u want extra cheese? Y or N: ")
bill = 0

if size == "S":
    bill = 15

elif size == "M":
    bill = 20
    
elif size == "L":
    bill = 25
    
else:
    print("Please try again...")

if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3
         
if extra_cheese == "Y":
    bill += 1

print(f"Pay {bill}$")
