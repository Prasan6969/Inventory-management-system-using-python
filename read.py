def read_products(file_path="product.txt"):
    """
    Reads product details from a text file.

    Args:
        file_path (str): Path to the product file (default is 'product.txt').

    Returns:
        list: A list of products, where each product is represented as a list containing:
              [productID, name, brand, quantity, price, creation].
              Returns an empty list if the file does not exist or is invalid.

    Notes:
        - Skips the first line if it contains 'productID' (assumed to be a header).
        - Only includes lines with exactly 6 comma-separated values.
    """
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("The text file you are searching for does not exist")
        return []  # returning empty list if file is not found
    
    if lines and "productID" in lines[0]:  # Skipping header
        lines = lines[1:]
    
    return [[item.strip() for item in line.strip().split(",")]
            for line in lines
            if len(line.strip().split(",")) == 6]  # keeps six items after splitting by taking comma as reference
    

def display_products(products):
    """
    Displays product details in a formatted table-like structure.

    Args:
        products (list): A list of products where each product is a list containing:
                         [productID, name, brand, quantity, price, creation].

    Returns:
        list: Returns the same list of products passed as input.

    Output:
        Prints product details (ProductID, Name, Brand, Quantity, Price, Creation)
        in a formatted manner to the console.
    """
    print("Shoes details\n")
    print('')
    for productID, name, brand, quantity, price, creation in products:
        print("ProductID: {0:<5} | Name: {1:<15} | Brand: {2:<15} | Quantity: {3:<8} | Price: {4:<6} | Creation: {5}".format(
            productID, name, brand, quantity, price, creation))
        print("------------------------------------------------------------------------------------------------------------------------------------")
    return products  # return the values of products as it is


def update_quantity(products, product_id, quantity_change):
    """
    Updates the stock quantity of a specific product.

    Args:
        products (list): List of products where each product is represented as:
                         [productID, name, brand, quantity, price, creation].
        product_id (str): The ID of the product whose quantity needs to be updated.
        quantity_change (int): The change in quantity (positive for restock, negative for sale).

    Returns:
        list: Updated list of products after applying the quantity change.

    Notes:
        - Prevents quantity from becoming negative. If attempted, displays an error and returns original list.
        - Displays a message indicating whether the update was successful or if the product ID was not found.
    """
    found = False
    updated_products = []
    for items in products:
        if items[0] == product_id:
            found = True
            new_quantity = int(items[3]) + quantity_change
            if new_quantity < 0:
                print("Error: Quantity cannot be negative for product {0}".format(product_id))
                return products  # returns original products if the stock is not valid
            updated_products.append([items[0], items[1], items[2], str(new_quantity), items[4], items[5]])
            print("====================================================================================")
            print("Stock updated for productID: {0} | productName: {1} | New Quantity: {2}".format(product_id, items[1], new_quantity))
            print("=====================================================================================")
        else:
            updated_products.append(items)    

    if not found:
        print("\nError: The product id is not found")
    return updated_products
