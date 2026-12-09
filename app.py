from controllers.user_controller import UserController
from controllers.product_controller import ProductController
from controllers.order_controller import OrderController


class BackendRouter:

    def __init__(self):
        self.user = UserController()
        self.product = ProductController()
        self.order = OrderController()

    def run(self):

        while True:
            print("\n===== Backend Router =====")
            print("1. User Management")
            print("2. Product Management")
            print("3. Order Management")
            print("4. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.user.show_users()

            elif choice == "2":
                self.product.show_products()

            elif choice == "3":
                self.order.show_orders()

            elif choice == "4":
                print("Exiting application. Thank you!")
                break

            else:
                print("Error: Invalid choice!")
                print("Please enter a number between 1 and 4.")


if __name__ == "__main__":
    router = BackendRouter()
    router.run()