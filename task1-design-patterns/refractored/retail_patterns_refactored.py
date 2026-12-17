"""Refactored code for Task 1. Only the Inventory component was redesigned."""

from abc import ABC, abstractmethod


class Cart:
    """Stores items currently placed in a shopping cart."""

    def __init__(self):
        self.items = []

    def add_item(self, item, quantity):
        self.items.append((item, quantity))
        print(f"Added {quantity} {item}(s) to the cart.")


class CartFactory:
    """Creates Cart objects."""

    @staticmethod
    def create_cart():
        return Cart()


class InventoryListener(ABC):
    """Interface every inventory subscriber must follow."""

    @abstractmethod
    def update(self, event_type, item, quantity):
        pass


class StockNotificationListener(InventoryListener):
    """Prints a message whenever stock changes (same job as the old observer)."""

    def update(self, event_type, item, quantity):
        print(f"Notification: {item} stock is now {quantity}.")


class LowStockAlertListener(InventoryListener):
    """Example of a new listener that only cares about low stock."""

    def update(self, event_type, item, quantity):
        print(f"Alert: {item} is running low ({quantity} left).")


class InventoryEventManager:
    """Keeps track of subscribers by event type and publishes events to them."""

    def __init__(self):
        self.listeners = {}

    def subscribe(self, event_type, listener):
        self.listeners.setdefault(event_type, []).append(listener)

    def unsubscribe(self, event_type, listener):
        if listener in self.listeners.get(event_type, []):
            self.listeners[event_type].remove(listener)

    def publish(self, event_type, item, quantity):
        for listener in self.listeners.get(event_type, []):
            listener.update(event_type, item, quantity)


class Inventory:
    """Stores stock and publishes an event whenever stock changes."""

    LOW_STOCK_LIMIT = 2

    def __init__(self, event_manager=None):
        self._stock = {}
        self.events = event_manager or InventoryEventManager()

    def get_stock(self, item):
        return self._stock.get(item, 0)

    def has_stock(self, item, quantity):
        return self.get_stock(item) >= quantity

    def add_item(self, item, quantity):
        if quantity <= 0:
            print("Quantity must be a positive number.")
            return False
        self._stock[item] = self.get_stock(item) + quantity
        self._publish_changes(item)
        return True

    def remove_item(self, item, quantity):
        if quantity <= 0 or not self.has_stock(item, quantity):
            return False
        self._stock[item] -= quantity
        self._publish_changes(item)
        return True

    def _publish_changes(self, item):
        quantity = self._stock[item]
        self.events.publish("stock_changed", item, quantity)
        if quantity <= self.LOW_STOCK_LIMIT:
            self.events.publish("low_stock", item, quantity)


class PaymentStrategy:
    """Defines the operation expected from a payment strategy."""

    def pay(self, amount):
        raise NotImplementedError


class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Processing {amount} via Credit Card.")


class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Processing {amount} via PayPal.")


class PaymentProcessor:
    """Processes payment using the selected strategy."""

    def __init__(self, strategy):
        self.strategy = strategy

    def process_payment(self, amount):
        self.strategy.pay(amount)


class RetailSystem:
    """Combines the cart, inventory, and payment components."""

    def __init__(self):
        self.cart = CartFactory.create_cart()
        self.payment_processor = PaymentProcessor(CreditCardPayment())
        self.inventory = Inventory()

    def add_item_to_inventory(self, item, quantity):
        self.inventory.add_item(item, quantity)

    def add_item_to_cart(self, item, quantity):
        if self.inventory.remove_item(item, quantity):
            self.cart.add_item(item, quantity)
        else:
            print(f"Not enough stock for {item}.")

    def checkout(self, amount):
        self.payment_processor.process_payment(amount)


if __name__ == "__main__":
    retail_system = RetailSystem()
    retail_system.add_item_to_inventory("Laptop", 5)
    retail_system.add_item_to_inventory("Phone", 10)
    retail_system.add_item_to_cart("Laptop", 2)
    retail_system.add_item_to_cart("Phone", 1)
    retail_system.checkout(1500)