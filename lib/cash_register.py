#!/usr/bin/env python3


class CashRegister:
    """Models a cash register with item tracking, discounts, and transaction voids."""

    def __init__(self, discount=0):
        # Default the backing field before validation so discount is always defined.
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Return the percentage discount (0-100) configured for this register."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """Set discount only when given an integer from 0 to 100 inclusive."""
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add an item and its cost to the register and record the transaction."""
        self.total = round(self.total + price * quantity, 2)
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {
                "item": item,
                "price": price,
                "quantity": quantity,
            }
        )

    def apply_discount(self):
        """Apply the configured percentage discount to the current total."""
        if self.discount:
            discounted_total = round(self.total * (100 - self.discount) / 100, 2)
            # Keep whole-dollar totals as ints so messages format as "$800." instead of "$800.0.".
            self.total = (
                int(discounted_total)
                if discounted_total.is_integer()
                else discounted_total
            )
            print(f"After the discount, the total comes to ${self.total}.")
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        """Undo the most recent transaction by updating total, items, and history."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_transaction = self.previous_transactions.pop()
        price = last_transaction["price"]
        quantity = last_transaction["quantity"]

        self.total = round(self.total - price * quantity, 2)
        # Guard against quantity == 0 because del items[-0:] would clear the list.
        if quantity > 0:
            del self.items[-quantity:]
