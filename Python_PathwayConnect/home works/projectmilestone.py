
shopping_cart = []

while True:
    print("Welcome to the Shopping Cart Program!")
    print("\nPlease select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Quit")

    action = input("Please enter an action: ")

    if action == "1":
        items = input("What item would you like to add? ")
        price = float(input(f"What is the price of '{items}'? "))
        shopping_cart.append((items, price))
        print(f"'{items}' has been added to the cart.\n")

    elif action == "2":
        print("The contents of the shopping cart are:")
        for i, (items, price) in enumerate(shopping_cart, start=1):
            print(f"{i}. {items} - ${price:.2f}")
        print()

    elif action == "3":
        item_number = int(input("Which item would you like to remove? "))
        if 1 <= item_number <= len(shopping_cart):
            items, _ = shopping_cart.pop(item_number - 1)
            print(f"'{items}' has been removed from the cart.\n")
            
        else:
            print("Invalid item number. Please try again.\n")
    elif action == "4":
        total_price = sum(price for _, price in shopping_cart)
        print(f"The total price of the items in the shopping cart is ${total_price:.2f}\n")
    elif action == "5":
        print("Thank you. Goodbye.")
        break
    else:
        print("Invalid choice. Please select a valid option.\n")
