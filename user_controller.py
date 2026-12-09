class UserController:

    def show_users(self):
        print("\n--- User Management ---")
        print("1. View Users")
        print("2. Add User")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("Displaying all users...")

        elif choice == "2":
            name = input("Enter user name: ").strip()

            if not name:
                print("Error: User name cannot be empty!")
            else:
                print(f"User {name} added successfully!")

        else:
            print("Error: Invalid user option!")