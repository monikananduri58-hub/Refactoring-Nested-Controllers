class OrderController:

    def show_orders(self):
        print("\n--- Order Management ---")
        print("1. View Orders")
        print("2. Create Order")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("Displaying all orders...")

        elif choice == "2":
            order_id = input("Enter order ID: ").strip()

            if not order_id:
                print("Error: Order ID cannot be empty!")
            else:
                print(f"Order {order_id} created successfully!")

        else:
            print("Error: Invalid order option!")