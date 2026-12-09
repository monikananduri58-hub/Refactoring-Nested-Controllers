class ProductController:

    def show_products(self):
        print("\n--- Product Management ---")
        print("1. View Products")
        print("2. Add Product")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("Displaying all products...")

        elif choice == "2":
            product = input("Enter product name: ").strip()

            if not product:
                print("Error: Product name cannot be empty!")
            else:
                print(f"Product {product} added successfully!")

        else:
            print("Error: Invalid product option!")