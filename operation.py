import read as r
import write as w
import datetime

def calculate_discount(creation, qty):
    """
    Calculates discount percentage based on creation type and quantity.

    Args:
        creation (str): Product creation type ('domestic' or 'international').
        qty (int): Quantity purchased.

    Returns:
        int: Discount percentage applied.
    """
    if qty > 10:
        if creation == "domestic":
            return 12  # 5% + extra 7%
        else:
            return 5
    return 0


def compute_line_total(price, qty, disc):
    """
    Computes the total line cost for a product considering discount.

    Args:
        price (int/float): Price per unit.
        qty (int): Quantity purchased.
        disc (int): Discount percentage.

    Returns:
        float: Total cost for the item after applying discount.
    """
    return price * qty * (1 - disc / 100)


def validate_quantity_input(quantity_str):
    """
    Validates quantity input.

    Args:
        quantity_str (str): Quantity entered by the user.

    Returns:
        tuple: (is_valid (bool), quantity (int), error_msg (str))
               - is_valid: True if valid, False otherwise
               - quantity: Validated integer quantity
               - error_msg: Error message if invalid
    """
    try:
        quantity = int(quantity_str.strip())
        if quantity <= 0:
            return False, 0, "Error: Please enter quantity greater than 0"
        return True, quantity, ""
    except ValueError:
        return False, 0, "Error: Please enter a valid quantity"


def validate_price_input(price_str):
    """
    Validates price input.

    Args:
        price_str (str): Price entered by the user.

    Returns:
        tuple: (is_valid (bool), price (int), error_msg (str))
    """
    try:
        price = int(price_str.strip())
        if price <= 0:
            return False, 0, "Error: Price must be positive."
        return True, price, ""
    except ValueError:
        return False, 0, "Error: Invalid price entered."


def validate_creation_type(creation):
    """
    Validates creation type of product.

    Args:
        creation (str): Creation type entered by user.

    Returns:
        tuple: (is_valid (bool), error_msg (str))
    """
    
    if creation.lower() not in ['domestic', 'international']:
        return False, "Error: Creation type must be 'domestic' or 'international'."
    return True, ""


def find_product_by_id(products, product_id):
    """
    Finds a product in the product list by product ID.

    Args:
        products (list): List of products.
        product_id (str): Product ID to search.

    Returns:
        list or None: Product if found, else None.
    """
    for product in products:
        if product[0] == product_id:
            return product
    return None


def process_sale_item(products, purchase_id, purchase_quantity):
    """
    Processes a sale item by checking stock, applying discount, and updating product list.

    Args:
        products (list): List of products.
        purchase_id (str): Product ID being purchased.
        purchase_quantity (int): Quantity being purchased.

    Returns:
        tuple: (success (bool), item_data (dict), updated_products (list), error_msg (str))
    """
    product = find_product_by_id(products, purchase_id)
    if not product:
        return False, None, products, "Error: ProductID {0} not found".format(purchase_id)
    
    if int(product[3]) < purchase_quantity:
        return False, None, products, "Error: Insufficient stock for {0}".format(purchase_id)
    
    discount = calculate_discount(product[5], purchase_quantity)
    cost = compute_line_total(int(product[4]), purchase_quantity, discount)
    
    item_data = {
        'id': product[0],
        'name': product[1],
        'brand': product[2],
        'qty': purchase_quantity,
        'price': product[4],
        'line_total': cost,
        'disc': discount,
        'creation': product[5]
    }
    
    # Update quantity in products
    updated_products = []
    for p in products:
        if p[0] == purchase_id:
            updated_p = p[:]
            updated_p[3] = str(int(p[3]) - purchase_quantity)
            updated_products.append(updated_p)
        else:
            updated_products.append(p)
    
    return True, item_data, updated_products, ""


def process_restock_item(products, restock_id, restock_qty):
    """
    Processes a restock item by updating stock quantity and computing cost.

    Args:
        products (list): List of products.
        restock_id (str): Product ID being restocked.
        restock_qty (int): Quantity to restock.

    Returns:
        tuple: (success (bool), item_data (dict), updated_products (list), error_msg (str))
    """
    product = find_product_by_id(products, restock_id)
    if not product:
        return False, None, products, "Error: Product ID {0} not found.".format(restock_id)
    
    cost = int(product[4]) * restock_qty
    item_data = {
        'id': product[0],
        'name': product[1],
        'brand': product[2],
        'qty': restock_qty,
        'price': product[4],
        'line_total': cost,
        'creation': product[5]
    }
    
    # Update quantity in products
    updated_products = []
    for p in products:
        if p[0] == restock_id:
            updated_p = p[:]
            updated_p[3] = str(int(p[3]) + restock_qty)
            updated_products.append(updated_p)
        else:
            updated_products.append(p)
    
    return True, item_data, updated_products, ""


def process_new_stock_item(products, restock_id, name, brand, price, creation, restock_qty):
    """
    Processes new stock item by adding or updating product in inventory.

    Args:
        products (list): List of products.
        restock_id (str): Product ID.
        name (str): Product name.
        brand (str): Brand name.
        price (int): Price per unit.
        creation (str): Creation type ('domestic'/'international').
        restock_qty (int): Quantity to restock.

    Returns:
        tuple: (success (bool), item_data (dict), updated_products (list), error_msg (str))
    """
    product = find_product_by_id(products, restock_id)
    
    if product:
        # Existing product - update quantity
        cost = price * restock_qty
        item_data = {
            'id': product[0],
            'name': product[1],
            'brand': product[2],
            'qty': restock_qty,
            'price': str(price),
            'line_total': cost,
            'creation': product[5]
        }
        
        # Update quantity in products
        updated_products = []
        for p in products:
            if p[0] == restock_id:
                updated_p = p[:]
                updated_p[3] = str(int(p[3]) + restock_qty)
                updated_products.append(updated_p)
            else:
                updated_products.append(p)
    else:
        # New product - add to products
        cost = price * restock_qty
        item_data = {
            'id': restock_id,
            'name': name,
            'brand': brand,
            'qty': restock_qty,
            'price': str(price),
            'line_total': cost,
            'creation': creation
        }
        
        updated_products = products[:]
        updated_products.append([restock_id, name, brand, str(restock_qty), str(price), creation])
    
    return True, item_data, updated_products, ""


def get_new_product_details(restock_id):
    """
    Gets details for a new product from user input.

    Args:
        restock_id (str): Product ID of the new product.

    Returns:
        tuple: (name (str), brand (str), price (int), creation (str))
    """
    print("Product ID {0} not found. Adding as new product.".format(restock_id))
    name = input("Enter product name: ").strip()
    brand = input("Enter brand name: ").strip()
    
    while True:
        is_valid, price, error_msg = validate_price_input(input("Enter price per unit: ").strip())
        if is_valid:
            break
        print(error_msg)
    
    while True:
        creation = input("Enter creation type (domestic/international): ").strip().lower()
        is_valid, error_msg = validate_creation_type(creation)
        if is_valid:
            break
        print(error_msg)
    
    return name, brand, price, creation


def handle_sale(products):
    """
    Handles sale operation by taking customer input, processing sales, and generating invoice.

    Args:
        products (list): List of products.

    Returns:
        list: Updated products after sale.
    """
    customer = input("Enter Customer Name: ").strip()
    date = datetime.date.today()
    items = []
    total = 0.0
    updated_products = products[:]
    print("\n\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")# Display current product details
    r.display_products(products)
    print("\n\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")# Display current product details

    
    while True:
        print("")
        purchase_id = input("Enter a ProductID or write 'done' to finish: ").strip()
        if purchase_id.lower() == 'done':
            break
        
        is_valid, purchase_quantity, error_msg = validate_quantity_input(input("Enter a quantity: ").strip())
        if not is_valid:
            print(error_msg)
            continue
        
        success, item_data, updated_products, error_msg = process_sale_item(updated_products, purchase_id, purchase_quantity)
        if not success:
            print(error_msg)
            continue
        
        items.append(item_data)
        total += item_data['line_total']
    
    if items:
        w.write_products(updated_products)
        generate_invoice = input("\nWould you like to generate an invoice for this sale? (yes/no): ").strip().lower()
        if generate_invoice == 'yes':
            w.generate_sale_invoice(customer, date, items, total)
    return updated_products


def handle_restock(products):
    """
    Handles restocking operation by updating stock and generating invoice.

    Args:
        products (list): List of products.

    Returns:
        list: Updated products after restock.
    """
    vendor = input("Enter vendor name: ").strip()
    date = datetime.date.today()
    items = []
    total = 0.0
    updated_products = products[:]

    while True:
        print("\n\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")# Display current product details
        r.display_products(updated_products)
        print("\n\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")# Display current product details
        restock_id = input("Enter Product ID to restock or write 'done' to finish: ").strip()
        if restock_id.lower() == 'done':
            break

        is_valid, restock_qty, error_msg = validate_quantity_input(input("Enter quantity to restock: ").strip())
        if not is_valid:
            print(error_msg)
            continue

        success, item_data, updated_products, error_msg = process_restock_item(updated_products, restock_id, restock_qty)
        if not success:
            print(error_msg)
            continue
        
        items.append(item_data)
        total += item_data['line_total']

    if items:
        w.write_products(updated_products)
        w.generate_restock_invoice(vendor, date, items, total)
    return updated_products


def handle_new_stock(products):
    """
    Handles adding new stock or new product entry to inventory.

    Args:
        products (list): List of products.

    Returns:
        list: Updated products after adding new stock.
    """
    vendor = input("Enter vendor name: ").strip()
    date = datetime.date.today()
    items = []
    total = 0.0
    updated_products = products[:]       
    
    while True:
        print("\n\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")# Display current product details
        r.display_products(products)
        print("\n\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")# Display current product details

        restock_id = input("Enter Product ID to restock or write 'done' to finish: ").strip()
        if restock_id.lower() == 'done':
            break 
        
        product = find_product_by_id(products, restock_id)
        
        if not product:
            # New product, get details from user
            name, brand, price, creation = get_new_product_details(restock_id)
        else:
            # Existing product, use existing details
            name = product[1]
            brand = product[2]
            price = int(product[4])
            creation = product[5]

        is_valid, restock_qty, error_msg = validate_quantity_input(input("Enter quantity to restock: ").strip())
        if not is_valid:
            print(error_msg)
            continue
                
        success, item_data, updated_products, error_msg = process_new_stock_item(updated_products, restock_id, name, brand, price, creation, restock_qty)
        if not success:
            print(error_msg)
            continue
        
        items.append(item_data)
        total += item_data['line_total']

    if items:
        w.write_products(updated_products)
        w.generate_restock_invoice(vendor, date, items, total)
    return updated_products
