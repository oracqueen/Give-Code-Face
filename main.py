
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

# Ask the customer to select a product category
print("\nWhich type of period-care product would you like?")
print("1. Menstrual Cup")
print("2. Reusable Pads")
print("3. Period Underwear")

choice = input("Enter your choice (1, 2 or 3): ")

# Decision 1: Select the product category
if choice == "1":
    print("\nMENSTRUAL CUP")
    print("1. Divette - Classic menstrual cup")
    print("2. Minette - Petite fit menstrual cup")
    print("3. Discette - Standard menstrual disc")

    cup_choice = input("Choose your cup (1, 2 or 3): ")

    if cup_choice == "1":
        product = "Divette"
    elif cup_choice == "2":
        product = "Minette"
    elif cup_choice == "3":
        product = "Discette"
    else:
        print("Invalid cup choice.")
        product = None

    # Ask if the customer wants accessories
    if product != None:
        accessory = input("\nWould you like accessories? (yes/no): ").lower()

        if accessory == "yes":
            print("\nChoose an accessory kit:")
            print("1. Cup Applicator")
            print("2. Cup Applicator + Steamer")
            print("3. Steamer")

            accessory_choice = input("Enter your choice: ")

            if accessory_choice == "1":
                extra = "Cup Applicator"
            elif accessory_choice == "2":
                extra = "Cup Applicator + Steamer"
            elif accessory_choice == "3":
                extra = "Steamer"
            else:
                print("Invalid accessory choice.")
                extra = None

            # Add accessory price to the main product
            if extra != None:
                products[product]["price"] += products[extra]["price"]
                products[product]["stock"] = min(
                    products[product]["stock"],
                    products[extra]["stock"]
                )

        elif accessory == "no":
            print("No accessories selected.")
        else:
            print("Invalid answer.")
            product = None

elif choice == "2":
    print("\nREUSABLE PADS")
    print("1. The Drizzle - Light flow")
    print("2. Overnight Bliss - Night protection")
    print("3. The Flow Show - Heavy flow")

    pad_choice = input("Choose your reusable pad (1, 2 or 3): ")

    if pad_choice == "1":
        product = "The Drizzle"
    elif pad_choice == "2":
        product = "Overnight Bliss"
    elif pad_choice == "3":
        product = "The Flow Show"
    else:
        print("Invalid pad choice.")
        product = None

elif choice == "3":
    print("\nPERIOD UNDERWEAR")
    print("Choose your size:")
    print("1. Small")
    print("2. Medium")
    print("3. Large")

    size = input("Enter your size (1, 2 or 3): ")

    if size == "1":
        product = "Period Underwear"
        size = "Small"
    elif size == "2":
        product = "Period Underwear"
        size = "Medium"
    elif size == "3":
        product = "Period Underwear"
        size = "Large"
    else:
        print("Invalid size.")
        product = None

else:
    print("Invalid category. Please restart the program.")
    product = None

# Continue only if a valid product was selected
if product != None:

    print("\nYour selected product is:", product)

    # Display size if period underwear was selected
    if product == "Period Underwear":
        print("Your selected size is:", size)

    print("Price: GH₵", products[product]["price"])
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
print("Unit price: GH₵", products[product]["price"])
print("Total price: GH₵", total_price)

print("\nA match made in menstrual heaven!")

# Ask the customer to confirm the order
confirm = input("\nWould you like to confirm your order? (yes/no): ").lower()

if confirm == "yes" or confirm == "y":
    print("\nYour order has been confirmed!")
    print("Order Number: DW2026-001")
    print("Thank you for shopping with Divine Woman!")

elif confirm == "no" or confirm == "n":
    print("\nYour order was not confirmed.")
    print("You can come back whenever you are ready.")

else:
    print("Invalid confirmation response.")
