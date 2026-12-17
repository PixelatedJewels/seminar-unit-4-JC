"""Inventory Service for the grocery system (Task 2).
This service has one responsibility: updating the stock count for an item.
It does not handle carts or payments. Those stay in other parts of the
system, so the inventory rules can change or be redeployed on their own.
"""


def update_stock(inventory, item, quantity):
    """Add quantity to an item's stock in the inventory dictionary.

    Parameters:
    inventory (dict): item name -> current stock, e.g. {"Laptop": 5}
    item (str): the item to restock
    quantity (int): how many units to add (must be a positive whole number)

    Returns:
    dict: {"message": ..., "stock": ...} on success,
    {"error": ...} on failure. The inventory is not changed on failure.
    """
    # Validation lives here in the service, not in the orchestrator, so
    # every caller gets the same business rules.
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return {"error": "Quantity must be a positive whole number."}

    if not isinstance(item, str) or not item.strip():
        return {"error": "Item name must be a non-empty string."}

    current_stock = inventory.get(item, 0)
    inventory[item] = current_stock + quantity

    return {"message": f"{item} stock updated.", "stock": inventory[item]}