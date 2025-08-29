import datetime

def write_products(products, file_path="product.txt"):
    """
    Writes product details to a text file.

    Args:
        products (list): A list of products, where each product is represented as:
                         [productID, name, brand, quantity, price, creation].
        file_path (str): Path to the product file where data will be written (default is 'product.txt').

    Returns:
        None

    Notes:
        - Overwrites the existing file if it already exists.
        - Each product is written as a comma-separated line.
        - A header row is written before product details.
    """
    try:
        with open(file_path, "w") as file:
            # Write header
            file.write("productID,name,brand,quantity,price,creation\n")
            # Write each product as a comma-separated line
            for product in products:
                file.write(",".join([str(item).strip() for item in product]) + "\n")
    except Exception as e:
        print("Error writing to the designated location: {0}".format(e))


def generate_sale_invoice(customer, date, items, total):
    """
    Generates a sales invoice text file for customer purchases.

    Args:
        customer (str): The name of the customer.
        date (str): The date of purchase.
        items (list): A list of dictionaries, each representing a purchased item with keys:
                      ['id', 'name', 'brand', 'qty', 'price', 'line_total', 'disc', 'creation'].
        total (float): The subtotal amount before VAT.

    Returns:
        None

    Notes:
        - Creates a uniquely named invoice file with timestamp (format: 'sale_invoice_YYYYMMDD_HHMMSS.txt').
        - VAT of 13% is added to the total.
        - If discounts exist, shows the total after discount.
        - Prints confirmation message with the invoice filename.
    """
    try:
        now = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = "sale_invoice_{0}.txt".format(now)
        vat_rate = 0.13
        total_with_vat = total * (1 + vat_rate)
        total_after_discount = sum(item['line_total'] for item in items) 
        has_discount = any(item['disc'] > 0 for item in items)  # Reflects discount already applied
        
        with open(file_path, "w") as file:
            file.write("--------SpeedzWear Sale Invoice----------\n")
            file.write("Customer: {0}\n".format(customer))
            file.write("Date: {0}\n\n".format(date))
            file.write("{:<20} | {:<15} | {:<15} | {:<8} | {:<10} | {:<12} | {:<8} | {}\n".format(
                "ProductID", "Name", "Brand", "Quantity", "Price/Unit", "Total Price", "Discount", "Creation"))
            file.write("-" * 100 + "\n")
            for item in items:
                file.write("{:<20} | {:<15} | {:<15} | {:<8} | {:<10} | {:<12.2f} | {:<8}% | {}\n".format(
                    item['id'], item['name'], item['brand'], item['qty'], item['price'], 
                    item['line_total'], item['disc'], item['creation']))
            file.write("\nTotal before VAT: {0:.2f}\n".format(total))
            file.write("VAT (13%): {0:.2f}\n".format(total_with_vat - total))
            file.write("Total with VAT: {0:.2f}\n".format(total_with_vat))
            if has_discount:
                file.write("Total after Discount: {0:.2f}\n".format(total_after_discount))
            else:
                file.write("Total after Discount: {0:.2f}\n".format(total_with_vat))
            file.write("\n--------Thanks for the purchase-------------")
        print("Sale invoice generated: {0}".format(file_path))
    except Exception as e:
        print("Error generating sale invoice: {0}".format(e))


def generate_restock_invoice(vendor, date, items, total):
    """
    Generates a restock invoice text file for vendor supply.

    Args:
        vendor (str): The name of the vendor.
        date (str): The date of restock.
        items (list): A list of dictionaries, each representing a restocked item with keys:
                      ['id', 'name', 'brand', 'qty', 'price', 'line_total'].
        total (float): The subtotal amount before VAT.

    Returns:
        None

    Notes:
        - Creates a uniquely named invoice file with timestamp (format: 'restock_invoice_YYYYMMDD_HHMMSS.txt').
        - VAT of 13% is added to the total.
        - Prints confirmation message with the invoice filename.
    """
    try:
        now = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = "restock_invoice_{0}.txt".format(now)
        vat_rate = 0.13
        total_with_vat = total * (1 + vat_rate)
        
        with open(file_path, "w") as file:
            file.write("--------SpeedzWear Restock Invoice----------\n")
            file.write("Vendor: {0}\n".format(vendor))
            file.write("Date: {0}\n\n".format(date))
            file.write("{:<20} | {:<15} | {:<15} | {:<8} | {:<10} | {:<12}\n".format(
                "ProductID", "Name", "Brand", "Quantity", "Price/Unit", "Total Price"))
            file.write("-" * 100 + "\n")
            for item in items:
                file.write("{:<20} | {:<15} | {:<15} | {:<8} | {:<10} | {:<12.2f}\n".format(
                    item['id'], item['name'], item['brand'], item['qty'], item['price'], item['line_total']))
            file.write("\nSubtotal (before VAT): {0:.2f}\n".format(total))
            file.write("VAT (13%): {0:.2f}\n".format(total_with_vat - total))
            file.write("Total with VAT: {0:.2f}\n".format(total_with_vat))
            file.write("\n--------Thanks for the purchase-------------")
        print("Restock invoice generated: {0}".format(file_path))
    except Exception as e:
        print("Error generating restock invoice: {0}".format(e))
