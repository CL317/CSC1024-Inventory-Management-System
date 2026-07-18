# To get the current date and time
import datetime

print("\nWelcome to The Python Inventory Management System")

file = open('products.txt', 'a') # Open a file named products.txt in append mode
file.close()

file = open('suppliers.txt', 'a') # Open a file named suppliers.txt in append mode
file.close()

file = open('orders.txt', 'a') # Open a file named orders.txt in append mode
file.close()


def menu(): # This is the menu function
    print('''Menu:
    [1] Add Product              [2] Add Supplier
    [3] Update Product Details   [4] Update Supplier Details
    [5] Place an Order           [6] View Inventory
    [7] Generate Report          [8] Exit
''')


def add_product(): # Function to add products

    # Read existing product IDs
    with open("products.txt", "r") as f:
        lines = f.readlines()

    # Extract existing product IDs
    product_id = [int(line.split(',')[0]) for line in lines if line.strip()]
    print(f"Product IDs that already exist: {product_id}")
    while True:
        try:
            while True:
                prod_id = int(input("Enter a new product ID: "))  # Let the user create a new product ID
                if 0<len(str(prod_id))<10: # Limit the length of input so it won't exceed the table
                    break
                else:
                    print('\nProduct ID is too long, please enter again')

            if prod_id >= 0:
                if prod_id not in product_id: #Let the user enter the product information
                    while True:
                        name = input("Enter the product name: ")
                        if 0 < len(name) < 30: # Limit the length of input so it won't exceed the table
                            break
                        else:
                            print('\nProduct name is too long, please enter again')
                    while True:
                        des = input("Enter the product description: ")
                        if 0 < len(des) < 60: # Limit the length of input so it won't exceed the table
                            break
                        else:
                            print('\nProduct description is too long, please enter again')
                    while True:
                        try:
                            price = float(input("Enter the product price(RM): "))
                            if 0<len(str(price))<14:
                                break
                            else:
                                print('\nProduct price is too high, please enter again')
                        except ValueError: # If the price is invalid (contains symbols) an error will appear
                            print('\nInvalid price, please enter again')

                    while True:
                        try:
                            quantity = int(input("Enter the product quantity: "))
                            if quantity <0:
                                print("Quantity cannot be negative. Enter a valid quantity") # Informs the user if a negative quantity is used
                            else:
                                break
                        except ValueError: # If the quantity is invalid (non integer) an error appears
                            print('\nInvalid quantity, please enter again')

                    # Append the new product details to the file
                    with open('products.txt', 'a') as f:
                        f.write(f'{prod_id},{name},{des},{price:.2f},{quantity}\n')
                    print("Product added!")
                else:
                    print('This ID already exists!')
            else:
                print('Invalid product ID')
            break
        except ValueError:
            print('Invalid input') # Error appears if invalid option is selected

    continue_adding = input("\nWould you like add another product? ([Y] to continue, any other key to return to the menu): ") #Prompts the user if they want to continue
    if continue_adding.lower() == 'y':
        add_product()  # restart the ordering
    else:
        print("Returning to menu...")
        return  # return to menu


def add_supplier(): #Function for adding supplier

    # Read existing supplier IDs
    with open("suppliers.txt", "r") as f:
        lines = f.readlines()

    # Extract existing supplier IDs
    supplier_id = [int(line.split(',')[0]) for line in lines if line.strip()]
    print(f"Supplier IDs that already exist: {supplier_id}")

    try:
        while True:
            sup_id = int(input("Enter a new supplier ID: "))  # Let the user create a new supplier ID
            if 0 < len(str(sup_id)) < 10: # Limit the length of input so it won't exceed the table
                break
            else:
                print('\nProduct ID is too long, please enter again')

        if sup_id >= 0:
            if sup_id not in supplier_id: #If the supplier ID entered does not exist, the user creates a new supplier
                while True:
                    name = input("Enter the name of the supplier: ")
                    if 0 < len(name) < 30: # Limit the length of input so it won't exceed the table
                        break
                    else:
                        print('\nSupplier name is too long, please enter again')

                while True:
                    email_address = input("Enter the email address of the supplier (e.g., john123@gmail.com): ")
                    if 0 < len(email_address) < 40: # Limit the length of input so it won't exceed the table
                        break
                    else:
                        print('\nSupplier email is too long, please enter again')

                while True:
                    try:
                        contact_num = int(input("Enter the contact number of the supplier (+60): "))
                        if 0<len(str(contact_num))<11: # Limit the length of input so it won't exceed the table
                            break
                        else:
                            print('\nSupplier contact number is too long, please enter again')
                    except ValueError: #Error appears if user inputs non integers
                        print('\nThis is not a valid contact number, please enter again.')

                # Append the new supplier details to the file
                with open('suppliers.txt', 'a') as f:
                    f.write(f'{sup_id},{name},{email_address},{contact_num}\n')
                print("Supplier added!")
            else:
                print('This ID already exists!')
        else:
            print('Invalid supplier ID')
    except ValueError:
        print('Invalid input')

    continue_adding = input(
        "\nWould you like add another supplier? ([Y] to continue, any other key to return to the menu): ")
    if continue_adding.lower() == 'y':
        add_supplier()  # restart the ordering
    else:
        print("Returning to menu...")
        return  # return to menu


def product_update():
    # Open a file named products.txt
    with open('products.txt', 'r') as f:
        lines = f.readlines()

    # If no products exist currently
    if not lines:
        print("No Existing Products")
        return

    product_list = []  # List to hold product details
    for line in lines:
        if line.strip():  # Skip empty lines
            product_details = line.strip().split(',')
            product_list.append({
                'id': int(product_details[0]),
                'name': product_details[1],
                'description': product_details[2],
                'price': float(product_details[3]),
                'quantity': int(product_details[4])
            })

    # Display all products in a table format
    print(f"{'ID':<10}{'Name':<30}{'Description':<60}{'Price (RM)':<15}{'Quantity':<10}")
    print("-" * 140)  # This adds lines to make it more clear
    for product in product_list:
        print(f"{product['id']:<10}{product['name']:<30}{product['description']:<60}{product['price']:<15.2f}{product['quantity']:<10}")
    print("-" * 140)  # This adds lines to make it more clear

    # Ask the user to select a product ID to update
    try:
        prod_id = int(input("Enter the product ID to update: "))
        # Find the selected product
        selected_product = next((product for product in product_list if product['id'] == prod_id), None)

        if selected_product:
            # Show current details of the selected product
            print(f"\nCurrent details for product ID {selected_product['id']}:")
            print(f"[1] Name          = {selected_product['name']}")
            print(f"[2] Description   = {selected_product['description']}")
            print(f"[3] Price (RM)    = {selected_product['price']:.2f}")
            print(f"[4] Quantity      = {selected_product['quantity']}")

            while True:
                # Ask which part of the product to update
                details = input("Which part would you like to update?: ")
                match details:
                    case "1":
                        while True:
                            selected_product['name'] = input("Update the product name: ").strip()
                            if 0<len(selected_product['name'])<30: # Limit the length of input so it won't exceed the table
                                print("Product name update successfully!")
                                break
                            else:
                                print('\nProduct name is too long, please enter again')
                        break
                    case "2":
                        while True:
                            selected_product['description'] = input("Update the product description: ").strip()
                            if 0<len(selected_product['description'])<60: # Limit the length of input so it won't exceed the table
                                print("Product description update successfully!")
                                break
                            else:
                                print('\nDescription is too long, please enter again')
                        break
                    case "3":
                        while True:
                            try:
                                selected_product['price'] = float(input("Update the product price (RM): ").strip())
                                if 0<len(str(selected_product['price']))<14: # Limit the length of input so it won't exceed the table
                                    print("Product price updated successfully!")
                                    break
                                else:
                                    print('\nPrice is too high, please enter again')
                            except ValueError:
                                print("\nInvalid price, please enter again")
                        break
                    case "4":
                        while True:
                            try:
                                quantity_choice = input(
                                    """[1] Add quantity\n[2] Subtract quantity\n[3] Change quantity\n[4] Exit\nSelect an operation for quantity: """)
                                match quantity_choice:
                                    case "1":
                                        add_quantity = int(input("Enter the quantity to add: ").strip())
                                        selected_product['quantity'] += add_quantity
                                        print("Quantity updated successfully!")
                                        break
                                    case "2":
                                        subtract_quantity = int(input("Enter the quantity to subtract: ").strip())
                                        new_quantity = selected_product['quantity'] - subtract_quantity
                                        if new_quantity < 0:
                                            print("Cannot subtract more than the current quantity.")
                                        else:
                                            selected_product['quantity'] = new_quantity
                                            print("Quantity updated successfully!")
                                            break
                                    case "3":
                                        new_quantity = int(input("Enter the new quantity: ").strip())
                                        selected_product['quantity'] = new_quantity
                                        print("Quantity updated successfully!")
                                        break
                                    case "4":
                                        print("Returning to menu...")
                                        break
                                    case _:
                                        print("Invalid input")
                            except ValueError:
                                print("Invalid option, please enter again")
                        break
                    case _:
                        print("Invalid input, enter a valid option")

            # Update the product information in the file
            with open('products.txt', 'w') as f:
                for product in product_list:
                    f.write(
                        f"{product['id']},{product['name']},{product['description']},{product['price']:.2f},{product['quantity']}\n")

            print("Product details updated successfully!")

        else:
            print("Product ID not found. Please try again.")

    except ValueError:
        print("Invalid input. Please enter a valid product ID.")

    # Ask if the user wants to update another product or return to the menu
    continue_updating = input(
        "\nWould you like to update another product? ([Y] to continue, any other key to return to the menu): ")
    if continue_updating.lower() == 'y':
        product_update()  # restart the update process
    else:
        print("Returning to menu...")
        return  # return to menu


def supplier_update():  # Function to update supplier information if necessary
    with open('suppliers.txt', 'r') as f:
        lines = f.readlines()

    if not lines:
        print("No Existing Suppliers")
        return

    supplier_list = []  # List to hold supplier details
    for line in lines:
        if line.strip():  # Skip empty lines
            supplier_details = line.strip().split(',')
            supplier_list.append({
                'id': int(supplier_details[0]),
                'name': supplier_details[1],
                'email': supplier_details[2],
                'contact': supplier_details[3]
            })

    # Display all suppliers in a table format
    print(f"\n{'ID':<10}{'Name':<30}{'Email':<40}{'Contact (+60)':<20}")
    print("-" * 100)  # This adds lines to make it more clear
    for supplier in supplier_list:
        print(f"{supplier['id']:<10}{supplier['name']:<30}{supplier['email']:<40}{supplier['contact']:<20}")
    print("-" * 100)  # This adds lines to make it more clear

    # Ask the user to select a supplier ID to update
    try:
        sup_id = int(input("Enter the Supplier ID to update: "))
        # Find the selected supplier
        selected_supplier = next((supplier for supplier in supplier_list if supplier['id'] == sup_id), None)

        if selected_supplier:
            # Show current details of the selected supplier
            print(f"\nCurrent details for Supplier ID {selected_supplier['id']}:")
            print(f"[1] Name    = {selected_supplier['name']}")
            print(f"[2] Email   = {selected_supplier['email']}")
            print(f"[3] Contact = {selected_supplier['contact']}")

            while True:
                # Ask which part of the supplier details to update
                details = input("Which part would you like to update? (1-3): ")
                match details:
                    case "1":
                        while True:
                            selected_supplier['name'] = input("Enter new supplier name: ").strip()
                            if 0<len(selected_supplier['name'])<30: # Limit the length of input so it won't exceed the table
                                print("Name updated successfully!")
                                break
                            else:
                                print('\nSupplier name is too long, please enter again')
                        break
                    case "2":
                        while True:
                            selected_supplier['email'] = input("Enter new supplier email: ").strip()
                            if 0<len(selected_supplier['email'])<40: # Limit the length of input so it won't exceed the table
                                print("Email updated successfully!")
                                break
                            else:
                                print('\nSupplier email too long, please enter again')
                        break
                    case "3":
                        while True:
                            try:
                                selected_supplier['contact'] = int(input("Enter new supplier contact: ").strip())
                                if 0<len(str(selected_supplier['contact']))<11: # Limit the length of input so it won't exceed the table
                                    print("Contact updated successfully!")
                                    break
                                else:
                                    print('\nSupplier contact too long, please enter again')
                            except ValueError:
                                print('\nInvalid contact, please enter again')
                        break
                    case _:
                        print("\nInvalid input, please select a valid option.")

            # Update the supplier information in the lines list
            updated_lines = []
            for supplier in supplier_list:
                updated_lines.append(f"{supplier['id']},{supplier['name']},{supplier['email']},{supplier['contact']}\n")

            # Write the updated lines back to the file
            with open('suppliers.txt', 'w') as f:
                f.writelines(updated_lines)

            print("Supplier details updated successfully!")
        else:
            print("Supplier ID not found. Please try again.")

    except ValueError:
        print("Invalid input. Please enter a valid supplier ID.")

    # Ask if the user wants to update another supplier or return to the menu
    continue_updating = input("\nWould you like to update another supplier? ([Y] to continue, any other key to return to the menu): ")
    if continue_updating.lower() == 'y':
        supplier_update()  # Restart the update process
    else:
        print("Returning to menu...")
        return  # Return to menu


def place_order(): #Function to place orders
    with open('products.txt', 'r') as f: # Opens products.txt file to check product availability
        products = f.readlines()

    if not products: # If there are no products to order
        print("There are no products to order.")
        return

    product_list = [] # Creates a list of products
    for line in products:
        if line.strip():  # Skip empty lines
            product_details = line.split(',')
            product_list.append({
                'id': int(product_details[0]),
                'name': product_details[1],
                'description': product_details[2],
                'price': float(product_details[3]),
                'quantity': int(product_details[4])
            })

    # Print header for product list
    print("Available products to order:")
    print(f"{'ID':<10}{'Name':<30}{'Description':<60}{'Price (RM)':<15}{'Quantity':<10}")
    print("-" * 140)  # This adds lines to make it more clear

    # Print product details in table format
    for product in product_list:
        print(f"{product['id']:<10}{product['name']:<30}{product['description']:<60}{product['price']:<15.2f}{product['quantity']:<10}")

    # Product selection process
    product_selection = None
    while product_selection is None:
        try:
            product_selection = int(input("\nEnter the product ID you want to order: "))
            selected_product = next((product for product in product_list if product['id']==product_selection),None) # Find product based on product_selection
            if product_selection not in [product['id'] for product in product_list]:
                print("Invalid product ID. Please select a valid product.")
                product_selection = None  # Reset product_selection if invalid

            # If the quantity of selected product = 0, it will tell user to choose another product or exist the program
            elif selected_product['quantity'] == 0:
                print(
                    f"Sorry, the product '{selected_product['name']}' is already sold out.")
                product_selection = None
                continue_order = input(
                    "\nWould you like to place another order? ([Y] to continue, any other key to return to the menu): ")
                if continue_order.lower() == 'y':
                    place_order()  # Restart the ordering
                else:
                    print("Returning to menu...")
                    return  # Return to menu

        except ValueError:
            print("Invalid input. Please enter a valid product ID.")


    selected_product = None
    for product in product_list:
        if product['id'] == product_selection:
            selected_product = product
            break

    # Order confirmation and validation
    if selected_product:
        current_time = datetime.datetime.now() #ADD THIS PART TO INITIALIZE CURRENT TIME VALUE FOR ORDER START
        while True:
            try:
                quantity = int(input(f"Enter the quantity of [{selected_product['name']}] to order: "))
                if quantity > 0:
                    if quantity > selected_product['quantity']:
                        print(f"Sorry, only {selected_product['quantity']} units are available. Please enter a lower quantity.")
                        continue  # Prompt the user again for the quantity
                    else: #Let the user confirm order
                        confirm = input(f"\nThe total price is RM{quantity * selected_product['price']:.2f}, enter [Y] to confirm or another key to quit: ")
                        if confirm.lower() == 'y':

                            current_time = datetime.datetime.now() #Gets the current date and time
                            print(f"Order successfully placed for {quantity} units of {selected_product['name']} at {current_time.replace(microsecond=0)}") #Show the user it is successful and the date and time and format it so there's no microseconds


                            # Update the product quantity in products.txt after placing order
                            selected_product['quantity'] -= quantity
                            with open('products.txt', 'w') as f:
                                for product in product_list:
                                    f.write(
                                        f"{product['id']},{product['name']},{product['description']},{product['price']:.2f},{product['quantity']}\n"
                                    )
                            break
                        else:
                            print("Order Cancelled. Returning to menu...")
                            return # Returns user to the menu
                else:
                    print("Quantity must be greater than 0")
            except ValueError:
                print("Invalid input. Enter a valid quantity.")

        # Generate Order ID and write to orders.txt
        with open('orders.txt', 'r') as f:
            orders = f.readlines()

        order_id = 1
        if orders:
            for line in (line.strip() for line in reversed(orders)):
                if line:
                    try:
                        latest_order_id = int(line.split(',')[0])
                        order_id = latest_order_id + 1
                        break
                    except ValueError:
                        continue

        # Write the new order to orders.txt
        with open('orders.txt', 'a') as f:
            f.write(f"{order_id}, {product_selection}, {selected_product['name']}, {quantity}, {current_time.replace(microsecond=0)}\n")

        # Prompt the user if they want to continue ordering or return to the menu
        continue_order = input("\nWould you like to place another order? ([Y] to continue, any other key to return to the menu): ")
        if continue_order.lower() == 'y':
            place_order()  # Restart the ordering
        else:
            print("Returning to menu...")
            return  # Return to menu


def inventory(): # Function for inventory view
    with open('products.txt', 'r') as f:
        inventory_status = f.readlines()

    if not inventory_status: #If inventory is empty
        print("Inventory is empty")
        return

    inventory_view = [] #create empty list to store details
    for line in inventory_status:
        if line.strip():
            product_details = line.split(',')
            inventory_view.append({
                'id': int(product_details[0]),
                'name': product_details[1],
                'description': product_details[2],
                'price': float(product_details[3]),
                'quantity': int(product_details[4])
            }) #Shows inventory details

    # Print header for inventory details
    print("Current Inventory:")
    print(f"{'ID':<10}{'Name':<30}{'Description':<60}{'Price (RM)':<15}{'Quantity':<10}")
    print("-" * 140)  # This adds lines to make it more clear

    for product in inventory_view:
        # Display product details in tabel format
        print(f"{product['id']:<10}{product['name']:<30}{product['description']:<60}{product['price']:<15.2f}{product['quantity']:<10}")

    # Prompt the user to return to the menu
    while True:
        back_to_menu = input("Press any key to return to the menu: ")
        match back_to_menu:
            case _:
                print('Returning to menu...')
                break


def report(): #Function to view report
    # Read products from products.txt
    with open('products.txt', 'r') as f:
        products = f.readlines()

    if not products: #If there are no products
        print("No products available.")
        return

    # Read orders from orders.txt
    with open('orders.txt', 'r') as f:
        orders = f.readlines()

    # check product data
    product_list = [] #create empty list to store details
    for line in products:
        if line.strip():
            product_details = line.split(',')
            product_list.append({
                'id': int(product_details[0]),
                'name': product_details[1],
                'price': float(product_details[3]),
                'quantity': int(product_details[4])
            })

    # check orders
    order_list = []
    for line in orders:
        if line.strip():
            order_details = line.split(',')
            order_list.append({
                'product_id': int(order_details[1]),
                'quantity': int(order_details[3]),
                'date_time': (order_details[4])
            })

    # Check product sales
    product_sales = {product['id']: 0 for product in product_list}
    for order in order_list:
        if order['product_id'] in product_sales:
            product_sales[order['product_id']] += order['quantity']

    # Generate report
    print("Product Report:")

    # Low Stock Products
    print("\nLow Stock Products (quantity < 10):")
    print(f"{'ID':<10}{'Name':<20}{'Quantity':<10}{'Unit Price (RM)'}")
    print("-" * 60)  # This adds lines to make it more clear
    for product in product_list:
        if product['quantity'] < 10:
            print(f"{product['id']:<10}{product['name']:<20}{product['quantity']:<10}{product['price']:.2f}")

    # Product Sales display
    print("\nProduct Sales:")
    print(f"{'ID':<10}{'Name':<20}{'Total Sales (RM)':<20}{'Units Sold'}")
    print("-" * 60)  # This adds lines to make it more clear
    for product in product_list:
        total_sales = product_sales[product['id']] * product['price']
        print(f"{product['id']:<10}{product['name']:<20}{total_sales: <20.2f}{product_sales[product['id']]:<10}")

    # Existing Orders
    if orders:
        print("\nExisting Orders:")
        print(f"{'Order ID':<10}{'Product ID':<12}{'Total Cost(RM)':<15}{'Units Ordered':<15}{'Date & Time'}")
        print("-" * 75)  # This adds lines to make it more clear
        for line in orders:
            order_details = line.strip().split(',')
            order_id = order_details[0]
            product_id = order_details[1]
            units_ordered = int(order_details[3])
            date_time = order_details[4]

            # Get product price for calculating total cost
            product_price = None
            for product in product_list:
                if product['id'] == int(product_id):
                    product_price = product['price']
                    break

            if product_price is not None:
                total_cost = units_ordered * product_price
                print(f"{order_id:<10}{product_id:<12}{total_cost:<15.2f}{units_ordered:<15}{date_time}")
            else:
                print(f"Product ID {product_id} not found for order ID {order_id}")
    else:
        print("No orders found.")

    # Prompts the user to return to menu
    while True:
        back_to_menu = input("Press any key to return to the menu: ")
        match back_to_menu:
            case _:
                print('Returning to menu...')
                break


def main(): #Main function to open the menu when the program begins
    while True:
        menu()
        choice = input("Please select an option: ")
        if choice == '1':
            add_product()                          # Option 1 is to add product
        elif choice == '2':
            add_supplier()                         # Option 2 is to add supplier
        elif choice == '3':
            product_update()                       # Option 3 is to update product details
        elif choice == '4':
            supplier_update()                      # Option 4 is to update supplier details
        elif choice == '5':
            place_order()                          # Option 5 is to place an order
        elif choice == '6':
            inventory()                            # Option 6 displays the inventory
        elif choice == '7':
            report()                               # Option 7 displays the report
        elif choice == '8':
            print("Exiting the program. Goodbye!") # Option 8 exits the program
            break
        else:
            print("Invalid choice, please select a valid option.")


main()