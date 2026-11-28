print("\t\t\t\t\t\t\t^^ Welcome to BLA7MA ^^")
#dishes of menu
menu = {
    "rice": {"small": 25, "medium": 40, "large": 60},
    
    "pasta": {"small": 30, "medium": 50, "large": 70},
    
    "beef burger": {"small": 50, "medium": 80, "large": 120},
    
    "chicken burger": {"small": 40, "medium": 60, "large": 90},
    
    "steak": 300,
    
    "salad": {"small": 29, "large": 49},
    
    "french fries": 49,
    
    "pepperoni pizza": {"small": 85, "medium": 120, "large": 160},
    
    "mix pizza": {"small": 90, "medium": 130, "large": 180},   
    
    "sausage pizza":{"small": 129, "medium": 149, "large": 179},
    
    "orange juice": 35,
    
    "lemonade": 30,
    
    "v cola": 20,
    
    "spiro spathis": 18
}
order=[]
total=0
#menu
print("\n\t\t\t\t\t\t\t\t<--Menu-->")
for item, sizes in menu.items():
    if isinstance(sizes, dict):
        print(f"{item}:")
        for size, price in sizes.items():
            print(f"  {size.capitalize()} - {price} EGP")
    else:
        print(f"{item}: {sizes} EGP")
#selecting order
while True:
    choice = input("Enter Your Order (or 'done' to finish): ").lower()
    if choice == "done":
        break
    elif choice in menu:
        if isinstance(menu[choice], dict):
            size_choice = input(f"Choose a size for {choice} (small, medium, large): ").lower()
            if size_choice in menu[choice]:
                order.append((choice, size_choice))
                total += menu[choice][size_choice]
            else:
                print("Invalid size! Please choose from 'small', 'medium', or 'large'.")
        else:
            order.append((choice, "N/A"))
            total += menu[choice]
    else:
        print("Dish not found!")
#order
print("\nYour Order:")
for item, size in order:
    if isinstance(menu[item], dict):
        print(f"{item} ({size}): {menu[item][size]} EGP")
    else:
        print(f"{item}: {menu[item]} EGP")

#Tax calculation
tax_rate=0.10
tax_amount=tax_rate*total
total_without_tax=total
total_with_tax=tax_amount+total

#Printing total
print("~~~~~~~~~~~""\nTotal without tax: ",total_without_tax,"EGP")

print("Total with tax: ",total_with_tax,"EGP")

print("~~~~~~~~~~~","\nTotal amount: ",total_with_tax,"EGP")

print("\t\t\t\t\tTaste the authentic taste and enjoy an unforgettable experience! ^_~ \n ","\t\t\t\t\t\t\t\t\tBLA7MA ^_~")