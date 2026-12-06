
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


# Select the main product category
while True:
    print("\nWhich type, angel?")
    print("1. Menstrual Cup")
    print("2. Reusable Pads")
    print("3. Period Underwear")

    choice = input("Enter your choice (1, 2 or 3): ").strip()

    if choice in ["1", "2", "3"]:
        break
    else:
        print("You didn't make a selection, angel. Please try again.")


# Decision 1: Select the product category
if choice == "1":

    print("\nMENSTRUAL CUP")
    print("Select your cup, divine woman!")

    # Ask the customer to choose a menstrual cup
    while True:
        print("1. Divette - Classic menstrual cup")
        print("2. Minette - Petite fit menstrual cup")
        print("3. Discette - Standard menstrual disc")

        cup_choice = input("Choose your cup (1, 2 or 3): ").strip()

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
            print("Invalid choice, angel. Please try again.")

    # Ask if the customer wants accessories
    while True:
        accessory = input("\nAccessories? (yes/no): ").lower().strip()

        if accessory == "yes" or accessory == "no":
            break
        else:
            print("Please answer yes or no, angel.")

    # Display accessory options if the customer answers yes
    if accessory == "yes":

        print("\nType of accessory kit:")

        while True:
            print("1. Cup Applicator")
            print("2. Cup Applicator + Steamer")
            print("3. Steamer")

            accessory_choice = input(
                "Choose your accessory kit (1, 2 or 3): "
            ).strip()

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
                print("Invalid choice, angel. Please try again.")

        # Add accessory price to the main product
        products[product]["price"] += products[extra]["price"]

        # Use the lower stock quantity for the combined order
        products[product]["stock"] = min(
            products[product]["stock"],
            products[extra]["stock"]
        )

    else:
        print("No accessories selected.")


elif choice == "2":

    print("\nREUSABLE PADS")
    print("Select your type, gorgeous!")

    # Ask the customer to choose a reusable pad
    while True:
        print("1. The Drizzle - Light flow")
        print("2. Overnight Bliss - Night protection")
        print("3. The Flow Show - Heavy flow")

        pad_choice = input(
            "Choose your reusable pad (1, 2 or 3): "
        ).strip()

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
            print("Invalid choice, gorgeous. Please try again.")


elif choice == "3":

    print("\nPERIOD UNDERWEAR")
    print("Select your size, beautiful!")

    # Ask the customer to choose a size
    while True:
        print("1. Small")
        print("2. Medium")
        print("3. Large")

        size_choice = input(
            "Choose your size (1, 2 or 3): "
        ).strip()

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
            print("Invalid size, beautiful. Please try again.")


# Continue only if a valid product was selected
if product is not None:

    print("\nYour chosen product is:", product)

    # Display the size if period underwear was selected
    if product == "Period Underwear":
        print("Your selected size is:", size)

    print("Price: GH₵", products[product]["price"])
    print("Available stock:", products[product]["stock"])


    # Ask the customer how many products they want
    while True:
        try:
            quantity = int(input("\nHow many, angel? "))

            # Check whether the quantity is valid
            if quantity <= 0:
                print(
                    "Please enter an amount above zero, angel."
                )

            # Check whether the requested quantity exceeds stock
            elif quantity > products[product]["stock"]:
                print(
                    "\nSorry, angel! We have",
                    products[product]["stock"],
                    product,
                    "available. Please enter another quantity."
                )

            else:
                # Exit the loop when a valid quantity is entered
                break

        except ValueError:
            print("Please enter a whole number, angel.")


    # Calculate the total price
    total_price = products[product]["price"] * quantity


    # Display the order details
    print("\n========== YOUR ORDER DETAILS ==========")
    print("Product:", product)

    if product == "Period Underwear":
        print("Size:", size)

    print("Quantity:", quantity)
    print("Unit price: GH₵", products[product]["price"])
    print("Total price: GH₵", total_price)


    # Display the appropriate message for the selected product
    if product in ["Divette", "Minette", "Discette"]:
        print("\nYour little cup of confidence awaits!")
    else:
        print("\nA match made in menstrual heaven!")


    # Ask the customer to confirm the order
    while True:
        confirm = input(
            "\nLove your choice? Let's finalise! (yes/no): "
        ).lower().strip()

        if confirm == "yes" or confirm == "y":
            print("\nYour order has been confirmed!")
            print(f"Total Cost Charged: GH₵ {total_price:.2f}")
            print("Order Number: DW2026-001")
            print("Thank you for shopping with Divine Woman!")
            break

        elif confirm == "no" or confirm == "n":
            print("\nYour order was not confirmed.")
            print("You can come back whenever you are ready.")
            break

        else:
            print(
                "Invalid response, angel. Please enter yes or no."
            )
