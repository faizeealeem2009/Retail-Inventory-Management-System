# Inventory Management & Invoice System

## Description
A Python-based console application using OOP and CSV file handling to manage products, shopping carts, billing and inventory stock.

## Features
- Add and display products.
- Add multiple products to cart.
- Combine quantities of repeated products.
- Validate product quantity and available stock.
- Calculate subtotal and apply 5% discount on bills of Rs. 1,000 or more.
- Generate invoice with a unique ID.
- Automatically update product stock after billing.

## Technologies Used
- Python
- OOP
- CSV Module
- OS Module
- Random Module
- Datetime Module
- Time Module

## How to Run

```bash
python inventory_week2.py
```

## CSV Files
- `products.csv` – Stores product details and stock.
- `sales.csv` – Stores product-wise sales details.
- `sale_item.csv` – Stores invoice summary.

## Test Cases
- Add product with valid details.
- Enter 0 for break add product loop.
- Check duplicate Product ID.
- Check invalid price and stock.
- Add the same product multiple times.
- Check insufficient stock validation.
- Test discount below and above Rs. 1,000.
- Verify stock deduction after invoice generation.

## Conclusion
This project demonstrates Python OOP concepts, exception handling, CSV file handling and basic retail billing operations.

## Project file

- `inventory_week2` --the main python program.