# Retail Management System

## Description

A Python-based GUI application using Tkinter and MySQL database connectivity to manage products, inventory, shopping carts, billing, invoice generation, sales records and CSV reports. The project demonstrates basic Python programming, OOP concepts, database operations and inventory management.

## Features

- Add and display products.
- Search, update and delete products.
- Check duplicate Product IDs.
- Manage product categories, prices, stock and reorder levels.
- Validate product details, quantities and available stock.
- Add multiple products to the shopping cart.
- Combine quantities when the same product is added repeatedly.
- Display cart details and remove products from the cart.
- Calculate subtotal and apply a 5% discount on bills of Rs. 1,000 or more.
- Generate invoices with unique IDs.
- Automatically deduct stock after successful invoice generation.
- View invoice history and sales reports.
- Generate low-stock reports.
- View inventory summary, including product count, total stock and inventory value.
- Dashboard displaying product count, stock units, sales today, invoice count and low-stock alerts.
- Refresh dashboard data.
- Export product, sales and sale item details to CSV files.

## Technologies Used

- Python
- Tkinter
- MySQL
- MySQL Connector
- CSV Module
- Datetime Module

## Requirements

- Python installed on the system.
- MySQL Server.
- The `mysql-connector-python` package.
- The `inventory` database with the required tables.

## How to Run

Install the MySQL Connector package:

```bash
pip install mysql-connector-python
```


Make sure MySQL Server is running and the `inventory` database and its three tables (`products`, `sales` and `sale_items`) have been created before running the program. Update the MySQL connection settings in the Python file if required.

## Database Tables

- `products` – Stores Product ID, product name, category, price, stock and reorder level.
- `sales` – Stores invoice ID, date, customer name, subtotal, discount and final amount.
- `sale_items` – Stores product-wise invoice details, quantities, unit prices and totals.

## CSV Export

The CSV Export option generates these files:

- `products_export.csv` – Stores product details and stock.
- `sales_export.csv` – Stores invoice and sales details.
- `sale_items_export.csv` – Stores product-wise invoice details.

The reports are exported from the database when the user selects the CSV Export option from the menu.

## Test Cases

- Add a product with valid details.
- Check duplicate Product ID.
- Check invalid price, stock and reorder level values.
- Search and update product details.
- Delete a product linked to previous sales.
- Add the same product multiple times and verify combined quantity.
- Check insufficient stock validation.
- Verify discount calculation below and above Rs. 1,000.
- Verify stock deduction after invoice generation.
- Check invoice history and sales report.
- Test low-stock report.
- Verify inventory summary and dashboard values.
- Test CSV export functionality.

## Conclusion

This project demonstrates Python programming, GUI development using Tkinter, OOP concepts, MySQL database connectivity, SQL queries, exception handling, transaction handling, inventory management, billing operations and CSV report generation.
