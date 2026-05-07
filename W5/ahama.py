import csv
from datetime import datetime

def read_dictionary(filename, key_column_name):
    """Read the contents of a CSV file into a compound
    dictionary and return the dictionary.

    Parameters
        filename: the name of the CSV file to read.
        key_column_name: the name of the column
            to use as the keys in the dictionary.
    Return: a compound dictionary that contains
        the contents of the CSV file.
    """
    compound_dict = {}
    try:
        with open(filename, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                key = row[key_column_name]
                compound_dict[key] = row
    except FileNotFoundError:
        print(f"Error: missing file\n[Errno 2] No such file or directory: '{filename}'")
    return compound_dict

def main():
    try:
        # Step 1: Call read_dictionary function and store the compound dictionary in a variable named products_dict.
        products_dict = read_dictionary('products.csv', 'ProductNumber')  # Assuming 'ProductNumber' is the header for product numbers

        # Step 2: Print the store name at the top of the receipt.
        print("Inkom Emporium\n")

        # Step 3: Open the request.csv file for reading.
        with open('request.csv', newline='') as request_file:
            # Step 4: Skip the first line of the request.csv file because it contains column headings.
            next(request_file)

            # Step 5: Initialize variables for receipt details.
            total_items = 0
            subtotal = 0.0

            # Step 6: Use a loop to read and process each row from the request.csv file.
            for row in csv.reader(request_file):
                # Step 7: Use the requested product number to find the corresponding item in the products_dict.
                product_number = row[0]
                try:
                    product_info = products_dict[product_number]

                    # Step 8: Print the list of ordered items.
                    product_name = product_info['ProductName']
                    quantity = int(row[1])
                    price = float(product_info['Price'])
                    print(f"{product_name}: {quantity} @ {price:.2f}")

                    # Step 9: Sum the number of ordered items and subtotal due.
                    total_items += quantity
                    subtotal += quantity * price

                except KeyError:
                    # Step 10: Handle KeyError when the product number is not found in products_dict.
                    print(f"Error: unknown product ID in the request.csv file\n'{product_number}'")

        # Step 11: Compute and print the sales tax amount (6% sales tax rate).
        sales_tax_rate = 0.06
        sales_tax = subtotal * sales_tax_rate

        # Step 12: Compute and print the total amount due.
        total = subtotal + sales_tax

        # Step 13: Print the number of ordered items, subtotal, sales tax, and total.
        print(f"\nNumber of Items: {total_items}")
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Sales Tax: {sales_tax:.2f}")
        print(f"Total: {total:.2f}")

    except PermissionError:
        print("Error: Permission error. Check file permissions.")

    # Step 14: Print a thank you message.
    print("\nThank you for shopping at the Inkom Emporium.")

    # Step 15: Get the current date and time and print it.
    current_date_and_time = datetime.now()
    print(f"{current_date_and_time:%a %b %d %Y %I:%M %p}")

if __name__ == "__main__":
    main()
