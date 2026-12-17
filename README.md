# Cash Register (Python OOP)

A Python object-oriented cash register model (`CashRegister`) that tracks purchased items, validates and applies percentage discounts, records transaction history, and voids the most recent transaction.

## Installation

Install project dependencies with Pipenv (Python 3.8+):

```bash
pipenv install
pipenv shell
```

## Usage

```python
from lib.cash_register import CashRegister

register = CashRegister(20)  # 20% discount (defaults to 0)
register.add_item("eggs", 0.98)
register.add_item("book", 5.00, 3)

print(register.items)  # ['eggs', 'book', 'book', 'book']
print(register.total)  # 15.98

register.void_last_transaction()
print(register.items)  # ['eggs']
print(register.total)  # 0.98

register.add_item("macbook air", 1000)
register.apply_discount()  # After the discount, the total comes to $800.78.
```

## API Reference

### `CashRegister(discount=0)`

**Attributes & Properties**
- `discount` *(property, `int`, 0–100 inclusive)*: Percentage discount applied by `apply_discount()`. Defaults to `0`. Assigning a non-integer, boolean, or out-of-range value prints `"Not valid discount"` and leaves the current discount unchanged.
- `total` *(`int | float`)*: Running total price, initialized to `0`.
- `items` *(`list[str]`)*: List of added item names, repeating each item according to its `quantity`.
- `previous_transactions` *(`list[dict]`)*: Stack of transaction dictionaries with `"item"`, `"price"`, and `"quantity"` keys.

**Methods**
- `add_item(item, price, quantity=1)`: Adds `price * quantity` to `total`, appends `item` `quantity` times to `items`, and appends the transaction to `previous_transactions`.
- `apply_discount()`: Reduces `total` by `discount`% and prints `After the discount, the total comes to $<total>.`. If `discount` is `0`, prints `There is no discount to apply.`.
- `void_last_transaction()`: Removes the most recent entry from `previous_transactions`, subtracts its cost from `total`, and removes its corresponding entries from `items`. If there are no transactions, prints `There is no transaction to void.`.

## Running Tests

Run the test suite with `pytest`:

```bash
pytest
```

## License

See [LICENSE.md](LICENSE.md).
