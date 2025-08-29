import read as r
import write as w
import operation as op
import datetime

def main():
    """
    Main function for running the SpeedzWear Inventory and Billing System.

    This function provides a menu-driven interface for:
    1. Selling products to customers.
    2. Updating existing stock (restocking products).
    3. Buying/adding new stock to the inventory.
    4. Exiting the program.

    Flow:
    - Reads and displays current product details from the product file.
    - Continuously prompts the user with options until exit is selected.
    - Calls corresponding functions from the 'operation' module depending on user choice.
    """
    while True:
        products = r.read_products()  # Load products from text file
        
        print("\n\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        r.display_products(products) 
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")# Display current product details
        
        # Menu options
        print("\n\n========================")
        print("Welcome to SpeedzWear")
        print("========================")
        print("\nChoose any one Option")
        print("-------------------------")
        print("1. Sell Products to Customer")
        print("2. Update existing stock")
        print("3. Buy new stock")
        print("4. Exit")
        print("")
        choice = input("Enter your option number: ").strip()
        
        # for Selling products to customer
        if choice == '1':   
            products = op.handle_sale(products)
                               
        # for updating the stocks
        elif choice == '2':
            products = op.handle_restock(products)
    
        # for buying new stocks
        elif choice == '3':
            products = op.handle_new_stock(products)
                        
        # for exiting the program  
        elif choice == '4':
            print("Exiting program. Thank you from SpeedzWear ♡ ♡ ♡")
            break
        else:
            print("Invalid choice. Please choose again!")

if __name__ == "__main__":
    main()
