"""Orchestrator for the grocery system (Task 2).
The orchestrator coordinates the Inventory Service. It prepares the input,
calls the service, and displays the result. It does NOT contain any of the
inventory rules (validation or stock math). Those stay inside
inventory_service.py, so the service can change without editing this file.
"""
from inventory_service import update_stock


def run_tests():
    # Successful operation: start with 5 laptops and add 5 more.
    print("Successful operation:")
    inventory = {"Laptop": 5}
    result = update_stock(inventory, "Laptop", 5)
    print(result)
    print(f"Inventory after update: {inventory}")
    print()

    # Unsuccessful or invalid operation: try to add a negative quantity.
    # The service should reject it and leave the inventory at 5.
    print("Unsuccessful or invalid operation:")
    invalid_inventory = {"Laptop": 5}
    result = update_stock(invalid_inventory, "Laptop", -2)
    print(result)
    print(f"Inventory after invalid update: {invalid_inventory}")


if __name__ == "__main__":
    run_tests()