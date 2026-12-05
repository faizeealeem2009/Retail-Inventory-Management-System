# Retail Inventory Management System

## Introduction

A Python-based console application for managing retail inventory, products, shopping carts, billing and invoices. This project demonstrates basic Python concepts, Object-Oriented Programming (OOP), CSV file handling and input validation.

## Features

### Product Management
- Add new products with ID, name, category, price and stock.
- Display all available products.
- Search products using Product ID.
- Update product price, stock and reorder level.
- Delete products with confirmation.
- Check low-stock products.
- View inventory summary, including total products, stock units, inventory value and categories.

### Cart & Billing
- Add multiple products to the cart.
- Combine quantities when the same product is added multiple times.
- Validate product quantity and available stock.
- Calculate bill subtotal.
- Apply a 5% discount on bills of Rs. 1,000 or more.
- Generate invoices with unique IDs.
- Automatically update product stock after billing.
- Store product-wise sales and invoice details.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- List, Dictionary, Tuple and Set
- Functions and Conditional Statements
- Exception Handling
- CSV Module
- OS Module
- Random Module
- Datetime Module
- Time Module

## Input Validation

- Product IDs must be unique.
- Only Accessories, Stationery and Storage categories are allowed.
- Product price must be greater than zero.
- Stock quantity and reorder level cannot be negative.
- Cart quantity must be valid and cannot exceed available stock.
- Invalid inputs are handled to prevent unexpected program termination.

## Data Storage

The project uses Python lists and dictionaries to manage product data during execution.

CSV files are used to store inventory and sales information:

- `products.csv` – Stores product details and stock.
- `sales.csv` – Stores product-wise sales details.
- `sale_item.csv` – Stores invoice summary.

## How to Run

1. Install Python on your system.
2. Open the project folder in VS Code or Terminal.
3. Run the Python file:

```bash
python inventory_week2.py
```

4. Follow the menu options to manage inventory and billing.

## Test Cases

- Add products with valid details.
- Check duplicate Product IDs.
- Test invalid price and stock values.
- Search for existing and missing products.
- Update and delete products.
- Check low-stock products and inventory summary.
- Add the same product multiple times to the cart.
- Test insufficient stock validation.
- Check discount below and above Rs. 1,000.
- Verify stock deduction after invoice generation.

## Project Files

- `inventory.py` – Basic inventory management program.
- `inventory_week2.py` – Inventory management and invoice system.
- `products.csv` – Product records.
- `sales.csv` – Sales records.
- `sale_item.csv` – Invoice records.

## Conclusion

This project demonstrates the practical use of Python programming concepts, OOP, exception handling and CSV file handling to build a simple retail inventory and billing system.