# Retail Management System

## Description

A Python-based GUI application using Tkinter and MySQL database connectivity to manage products, inventory, shopping carts, sales, invoice generation and CSV exports.

## Features

- Add and display products.
- Search, update and delete products.
- Check duplicate Product IDs.
- Add multiple products to cart.
- Combine quantities of repeated products.
- Validate product quantity and available stock.
- Calculate subtotal and apply a 5% discount on bills of Rs. 1,000 or more.
- Generate invoices with unique IDs.
- Automatically deduct stock after successful invoice generation.
- View shopping cart details.
- Remove products from cart.
- View invoice history and sales reports.
- Generate low stock reports.
- View inventory summary.
- Dashboard showing product count, stock units, sales today, invoice count and low-stock alerts.
- Refresh dashboard data.
- Export product, sales and sale item details to CSV files.

## Technologies Used

- Python
- Tkinter
- MySQL
- MySQL Connector
- CSV Module
- Datetime Module

## How to Run

```bash
pip install mysql-connector-python
python inventory_week4.py
```

Make sure MySQL Server is running and the `inventory` database and its three tables (`products`, `sales` and `sale_items`) have been created before running the program. Update the MySQL connection settings in the Python file if required.

## Database Tables

- `products` – Stores product details, categories, prices, stock and reorder levels.
- `sales` – Stores invoice IDs, dates, customer names, subtotal, discount and total amounts.
- `sale_items` – Stores product-wise invoice details, quantities and prices.

## CSV Export

- `products_export.csv` – Stores product details and stock.
- `sales_export.csv` – Stores invoice and sales details.
- `sale_items_export.csv` – Stores product-wise invoice details.

CSV files are generated when the user selects the CSV Export option from the menu.

## Test Cases

- Add product with valid details.
- Check duplicate Product ID.
- Check invalid price and stock values.
- Search and update product details.
- Delete a product linked to previous sales.
- Add the same product multiple times.
- Check insufficient stock validation.
- Verify discount calculation.
- Verify stock deduction after invoice generation.
- Check invoice history and sales report.
- Test low stock report.
- Verify inventory summary.
- Test CSV export functionality.

## Conclusion

This project demonstrates Python programming, GUI development using Tkinter, MySQL database connectivity, exception handling, SQL queries, inventory management, billing operations and CSV report generation.

## Project File

- `inventory_week4.py` – The main Python program.
