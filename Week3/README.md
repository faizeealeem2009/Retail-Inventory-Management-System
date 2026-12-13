# Retail Management System

## Description

A Python-based console application using MySQL database connectivity to manage products, inventory, shopping carts, sales, invoice generation and automatic CSV reports.

## Features

- Add and display products.
- Search, update and delete products.
- Check duplicate Product IDs.
- Add multiple products to cart.
- Combine quantities of repeated products.
- Validate product quantity and available stock.
- Calculate subtotal and apply discount.
- Generate invoices with unique IDs.
- Automatically deduct stock after successful invoice generation.
- View invoice history.
- Generate low stock reports.
- Automatically export inventory details to `inventory_report.csv`.
- Automatically export invoice and sales item details to `sales_report.csv`.
- Refresh CSV reports when the application starts and after successful product or invoice changes.
- Keep CSV export options out of the main menu.

## Technologies Used

- Python
- MySQL
- MySQL Connector
- CSV Module
- Datetime Module

## How to Run

```bash
pip install mysql-connector-python
python inventory_week3.py
```

Make sure MySQL Server is running and the `inventory` database and its three tables (`products`, `sales` and `sale_items`) have been created before running the program. Update the MySQL connection settings in the Python file if required.

## Database Tables

- `products` – Stores product details, categories, prices and stock.
- `sales` – Stores invoice, date, customer and total amount details.
- `sale_items` – Stores product-wise invoice details, quantities and prices.

## CSV Reports

- `inventory_report.csv` – Stores Product ID, Name, Category, Price, Stock and Reorder Level.
- `sales_report.csv` – Stores Invoice ID, Date, Customer, Product, Quantity, Unit Price, line subtotal, Discount and Final Amount.

Both reports are generated automatically when the application starts and refreshed after successful product additions, updates, deletions and invoice generation. The CSV files are overwritten with the latest database data.

## Test Cases

- Add product with valid details.
- Check duplicate Product ID.
- Check invalid price and stock.
- Search and update product details.
- Delete a product linked to previous sales.
- Add the same product multiple times.
- Check insufficient stock validation.
- Verify discount calculation.
- Verify stock deduction after invoice generation.
- Check invoice history.
- Test low stock report.
- Verify automatic creation and updating of inventory CSV report.
- Verify automatic creation and updating of sales CSV report.

## Conclusion

This project demonstrates Python programming, MySQL database connectivity, exception handling, SQL queries, transaction handling, inventory management, billing operations and automatic CSV report generation.

## Project File

- `inventory_week3.py` – The main Python program.
