from inventory_service import update_stock

def run_tests():
	print("Successful operation:")
	inventory = {"Laptop": 5}
	result = update_stock(inventory, "Laptop", 5)
	print(result)
	print(f"Inventory after update: {inventory}")
	print()
	print("Unsuccessful or invalid operation:")
	invalid_inventory = {"Laptop": 5}
	result = update_stock(invalid_inventory, "Laptop", -2)
	print(result)
	print(f"Inventory after invalid update: {invalid_inventory}")

if __name__ == "__main__":
	run_tests()