
def menu():
    print("\n" + "=" * 30)
    print("  CAMPUS TECHNOLOGY INVENTORY")
    print("=" * 30)
    print("1. Look up equipment")
    print("2. Add new equipment")
    print("3. Change equipment quantity")
    print("4. Delete equipment")
    print("5. Display complete inventory")
    print("6. Display reorder report")
    print("7. Quit")
    print("=" * 30)

def campus_inventory_system():
   inventory = {} #initialize empty dictionary
   while True:
        print()
        #input("Press enter for the Main menu...")
        menu()
        choice = input("Enter your choice (1-7): ")

        # Choice 1: Look up equipment
        if choice == "1":
            if len(inventory) == 0:
                print("\nThe inventory is currently empty. Select choice 2 to Add new equipment.")
                continue
            name = input("Enter the equipment name to look up: ").lower()
            if name in inventory:
                item = inventory[name]
                print(f"\nItem Found: {name}")
                print(f"Current Quantity: {item['quantity']}")
            else:
                print(f"\nError: '{name}' not found in the inventory.Use choice 2 to Add new equipment.")

        # Choice 2: Add new equipment
        elif choice == "2":
            print("\n--- Add New Equipment ---")
            name = input("Enter the name of the new equipment: ").lower()
            if name in inventory:
                print(f"\nError: '{name}' already exists. Use choice 3 to change quantity.")
            else:
                qty = int(input("Enter initial quantity: "))
                min_req = int(input("Enter minimum required quantity: "))
                inventory[name] = {"quantity": qty, "min_required": min_req}
                print(f"\nSuccess: {qty} {name} has been added to the inventory.")

        # Choice 3: Change equipment quantity
        elif choice == "3":
            print("\n--- Change Equipment Quantity ---")
            name = input("Enter the equipment name to update: ").lower()
            if name in inventory:
                new_qty = int(input(f"Enter new quantity for {name} (Current: {inventory[name]['quantity']}): "))
                inventory[name]["quantity"] = new_qty
                print(f"\nSuccess: Updated {name} quantity to {new_qty}.")
            else:
                print(f"\nError: '{name}' not found in the inventory.")

        # Choice 4: Delete equipment
        elif choice == "4":
            print("\n--- Delete Equipment ---")
            name = input("Enter the equipment name to delete: ").lower()
            if name in inventory:
                confirm = input(f"Are you sure you want to delete {name}? (y/n): ").lower()
                if confirm == 'y':
                    del inventory[name]
                    print(f"\nSuccess: '{name}' has been removed from the inventory.")
                else:
                    print("\nDeletion canceled.")
            else:
                print(f"\nError: '{name}' not found in the inventory.")

        # Choice 5: Display complete inventory
        elif choice == "5":
            print("\n" + "-" * 55)
            print(f"{'EQUIPMENT NAME':<25} | {'CURRENT QTY':<12} | {'MIN REQUIRED':<12}")
            print("-" * 55)
            if not inventory:
                print("The inventory is currently empty.")
            for name, details in inventory.items():
                print(f"{name:<25} | {details['quantity']:<12} | {details['min_required']:<12}")
            print("-" * 55)

        # Choice 6: Display reorder report
        elif choice == "6":
            print("\n" f" {'REORDER REPORT (Low Stock Items)':^53}")
            print()
            print(f"{'EQUIPMENT NAME':<25} | {'CURRENT QTY':<12} | {'MIN REQUIRED':<12}")
            print("-" * 55)

            reorder_needed = False
            for name, details in inventory.items():
                if details["quantity"] < details["min_required"]:
                    print(f"{name:<25} | {details['quantity']:<12} | {details['min_required']:<12}")
                    reorder_needed = True

            if not reorder_needed:
                print("All items are adequately stocked. No reorders needed!")
            print("-" * 55)

        # Choice 7: Quit
        elif choice == "7":
            print("\nExiting Campus Technology Inventory System. Goodbye!")
            break

        # Handling invalid menu selections
        else:
            print("\nInvalid selection! Please enter a number between 1 and 7.")


# Run the program
campus_inventory_system()