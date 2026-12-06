# DIVINE WOMAN MENSTRUAL CARE E-COMMERCE APP

print("======================================")
print(" WELCOME TO DIVINE WOMAN MENSTRUAL CARE ")
print("======================================")
print("Find the period-care companion your yoni approves of!")

# Sample product prices and available stock (in Ghana cedis)
products = {
    "Divette": {"price": 80.00, "stock": 20},
    "Minette": {"price": 70.00, "stock": 15},
    "Discette": {"price": 90.00, "stock": 12},
    "The Drizzle": {"price": 45.00, "stock": 25},
    "Overnight Bliss": {"price": 55.00, "stock": 20},
    "The Flow Show": {"price": 60.00, "stock": 18},
    "Period Underwear": {"price": 100.00, "stock": 15},
    "Cup Applicator": {"price": 30.00, "stock": 10},
    "Steamer": {"price": 50.00, "stock": 10},
    "Cup Applicator + Steamer": {"price": 75.00, "stock": 8}
}

# Initialize variables
product = None
size = None
extra = None

# Loop for Main Category Selection
while True:
    print("\nWhich type of period-care product would you like?")
    print("1. Menstrual Cup")
    print("2. Reusable Pads")
    print("3. Period Underwear")
    
    choice = input("Enter your choice (1, 2 or 3): ")
    if choice in ["1", "2", "3"]:
        break
    else:
        print("you didn't make a selection angel")

# Decision 1: Select the product category
if choice == "1":
    print("\nMENSTRUAL CUP")
    while True:
        print("1. Divette - Classic menstrual cup")
        print("2. Minette - Petite fit menstrual cup")
        print("3. Discette - Standard menstrual disc")
        
        cup_choice = input("Choose your cup (1, 2 or 3): ")
        if cup_choice == "1":
            product = "Divette"
            break
        elif cup_choice == "2":
            product = "Minette"
            break
        elif cup_choice == "3":
            product = "Discette"
            break
        else:
            print("you didn't make a selection angel\n")

    # Ask if the customer wants accessories
    while True:
        accessory = input("\nWould you like accessories? (yes/no): ").lower().strip()
        if accessory in ["yes", "no"]:
            break
        else:
            print("you didn't make a selection angel")

    if accessory == "yes":
        while True:
            print("\nChoose an accessory kit:")
            print("1. Cup Applicator")
            print("2. Cup Applicator + Steamer")
            print("3. Steamer")
            
            accessory_choice = input("Enter your choice (1, 2 or 3): ")
            if accessory_choice == "1":
                extra = "Cup Applicator"
                break
            elif accessory_choice == "2":
                extra = "Cup Applicator + Steamer"
                break
            elif accessory_choice == "3":
                extra = "Steamer"
                break
            else:
                print("you didn't make a selection angel")

        # Add accessory price to the main product
        if extra is not None:
            products[product]["price"] += products[extra]["price"]
            products[product]["stock"] = min(
                products[product]["stock"],
                products[extra]["stock"]
            )
    else:
        print("No accessories selected.")

elif choice == "2":
    print("\nREUSABLE PADS")
    while True:
        print("1. The Drizzle - Light flow")
        print("2. Overnight Bliss - Night protection")
        print("3. The Flow Show - Heavy flow")
        
        pad_choice = input("Choose your reusable pad (1, 2 or 3): ")
        if pad_choice == "1":
            product = "The Drizzle"
            break
        elif pad_choice == "2":
            product = "Overnight Bliss"
            break
        elif pad_choice == "3":
            product = "The Flow Show"
            break
        else:
            print("you didn't make a selection angel\n")

elif choice == "3":
    print("\nPERIOD UNDERWEAR")
    while True:
        print("Choose your size:")
        print("1. Small")
        print("2. Medium")
        print("3. Large")
        
        size_choice = input("Enter your size (1, 2 or 3): ")
        if size_choice == "1":
            product = "Period Underwear"
            size = "Small"
            break
        elif size_choice == "2":
            product = "Period Underwear"
            size = "Medium"
            break
        elif size_choice == "3":
            product = "Period Underwear"
            size = "Large"
            break
        else:
            print("you didn't make a selection angel\n")

# Continue only if a valid product was selected
if product is not None:
    print("\nYour selected product is:", product)
    
    # Display size if period underwear was selected
    if product == "Period Underwear":
        print("Your selected size is:", size)

    print("Price: GH‵", products[product]["price"])
    print("Available stock:", products[product]["stock"])

    # Ask the customer for a quantity
    while True:
        try:
            quantity = int(input("\nHow many would you like to order? "))
            
            # Check if the quantity is valid
            if quantity <= 0:
                print("Invalid quantity. Please enter a number above zero.")
            # Check if the requested quantity exceeds available stock
            elif quantity > products[product]["stock"]:
                print("\nSorry, that quantity is not available.")
                print("We currently have", products[product]["stock"], "available.")
                print("Please try again with an available quantity.")
            else:
                # If the quantity is valid, leave the loop
                break
        except ValueError:
            print("Invalid input! Please enter a whole number.")

    # Calculate the total price after a valid quantity is entered
    total_price = products[product]["price"] * quantity

    # Display the order details
    print("\n========== ORDER DETAILS ==========")
    print("Product:", product)
    if product == "Period Underwear":
        print("Size:", size)
    print("Quantity:", quantity)
    print("Unit price: GH‵", products[product]["price"])
    print("Total price: GH‵", total_price)
    
    print("\nA match made in menstrual heaven!")

    # Ask the customer to confirm the order
    while True:
        confirm = input("\nWould you like to confirm your order? (yes/no): ").lower().strip()
        if confirm in ["yes", "y"]:
            print("\nYour order has been confirmed!")
            print(f"Total Cost Charged: GH‵ {total_price:.2f}")
            print("Order Number: DW2026-001")
            print("Thank you for shopping with Divine Woman!")
            break
        elif confirm in ["no", "n"]:
            print("\nYour order was not confirmed.")
            print("You can come back whenever you are ready.")
            break
        else:
            print("Invalid confirmation response. Please enter 'yes' or 'no'.")

