import csv
import os
import random
from datetime import datetime
import time

products = []

class Products:
    def __init__(self, pid, name, category, price, stock):
        self.pid = pid
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def display(self):
        print(f"Product Id:{self.pid}")
        print(f"Product Name:{self.name}")
        print(f"Category:{self.category}")
        print(f"Price:{self.price}")
        print(f"Stock:{self.stock}")

    @classmethod
    def get_product(cls):
        while True:
            try:
                pid = int(input("Enter Product ID: "))

                if pid == 0:
                    break

                if pid < 0:
                    raise ValueError("Product ID must be positive!")

                if os.path.exists("products.csv"):
                    with open("products.csv", "r", newline="") as file:
                        reader = csv.DictReader(file)

                        for row in reader:
                            if int(row["PID"]) == pid:
                                raise ValueError("Product ID Already Exists!")

                name = input("Enter Product Name: ")
                if name.strip() == "":
                    raise ValueError("Product Name Cannot be Empty!")

                categories = ["Accessories", "Stationary", "Storage"]
                category = input("Enter Category: ")
                if category not in categories:
                    raise ValueError("Invalid Category!")

                Price = float(input("Enter Price: "))
                if Price <= 0:
                    raise ValueError("Price Must be Greater than Zero!")

                stock = int(input("Enter Stock Quantity: "))
                if stock < 0:
                    raise ValueError("Stock Cannot be negative!")

                product = cls(pid, name, category, Price, stock)
                products.append(product)

                headerrow = ["PID", "Name", "Category", "Price", "Stock"]

                file_exists = os.path.exists("products.csv")

                with open("products.csv", "a", newline="") as file:
                    writer = csv.writer(file)

                    if not file_exists or os.path.getsize("products.csv") == 0:
                        writer.writerow(headerrow)

                    writer.writerow([pid, name, category, Price, stock])

                print("Product Saved Successfully!")

            except ValueError as e:
                print("Invalid Input:", e)

            except Exception as e:
                print("Error:", e)

class Cart:
    products = []
    cart_items = []

    def add_product(self):
        try:
            self.products = []

            if not os.path.exists("products.csv"):
                print("Product File Not Found!")
                return

            with open("products.csv", "r", newline="") as f1:
                csvreader = csv.DictReader(f1)

                for c in csvreader:
                    self.products.append(c)

            pid = int(input("Enter Product Id: "))

            for product in self.products:
                if int(product["PID"]) == pid:
                    Quantity = int(input("Enter Quantity: "))

                    if Quantity <= 0:
                        raise ValueError("Quantity Must be Greater than Zero!")

                    available_stock = int(product["Stock"])
                    found = False

                    for item in self.cart_items:
                        if int(item[0]["PID"]) == pid:
                            new_quantity = item[1] + Quantity

                            if new_quantity > available_stock:
                                raise ValueError("Insufficient Stock! Available Stock: " + str(available_stock))

                            item[1] = new_quantity
                            found = True
                            break

                    if found == False:
                        if Quantity > available_stock:
                            raise ValueError("Insufficient Stock! Available Stock: " + str(available_stock))

                        self.cart_items.append([product, Quantity])

                    print("Product Added to Cart!")
                    return

            print("Product Not Found!")

        except ValueError as e:
            print("Invalid Input:", e)

        except Exception as e:
            print("Error:", e)

    def display_cart(self):
        total = 0

        if len(self.cart_items) == 0:
            print("Cart is Empty!")
            return

        for item in self.cart_items:
            product = item[0]
            Quantity = item[1]

            subtotal = float(product["Price"]) * Quantity

            print(f"Product Name:{product['Name']}")
            print(f"Price:{product['Price']}")
            print(f"Quantity:{Quantity}")
            print(f"Subtotal:{subtotal}")
            total += subtotal

        print("Total:", total)

    def generate_invoice(self):
        if len(self.cart_items) == 0:
            print("Cart is Empty!")
            return

        try:
            # Read latest stock from products.csv
            latest_products = []

            with open("products.csv", "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    latest_products.append(row)

            # Check stock again before generating invoice
            for item in self.cart_items:
                cart_product = item[0]
                quantity = item[1]
                product_found = False

                for product in latest_products:
                    if int(product["PID"]) == int(cart_product["PID"]):
                        product_found = True

                        if quantity > int(product["Stock"]):
                            print("Insufficient Stock for:", product["Name"])
                            print("Available Stock:", product["Stock"])
                            return

                        break

                if product_found == False:
                    print("Product Not Found in Inventory!")
                    return

            invoice_id = "INV-" + str(random.randint(10000, 99999))

            if os.path.exists("sale_item.csv"):
                while True:
                    invoice_exists = False

                    with open("sale_item.csv", "r", newline="") as file:
                        reader = csv.DictReader(file)

                        for row in reader:
                            if row["Invoice ID"] == invoice_id:
                                invoice_exists = True
                                break

                    if invoice_exists == False:
                        break

                    invoice_id = "INV-" + str(random.randint(10000, 99999))

            current_time=time.strftime("%H:%M:%S")
            date=datetime.now().date()
            customer = input("Enter Customer Name: ")

            if customer.strip() == "":
                print("Customer Name Cannot be Empty!")
                return

            subtotal = 0
            total_quantity = 0
            product_names = []

            sales_header = ["Invoice ID", "Product ID", "Product Name", "Price", "Quantity", "Subtotal"]
            sales_exists = os.path.exists("sales.csv")

            with open("sales.csv", "a", newline="") as file:
                writer = csv.writer(file)

                if not sales_exists or os.path.getsize("sales.csv") == 0:
                    writer.writerow(sales_header)

                for item in self.cart_items:
                    product = item[0]
                    quantity = item[1]

                    price = float(product["Price"])
                    item_total = price * quantity

                    subtotal += item_total
                    total_quantity += quantity
                    product_names.append(product["Name"])

                    writer.writerow([invoice_id, product["PID"], product["Name"], price, quantity, item_total])

            if subtotal >= 1000:
                discount = subtotal * 0.05
            else:
                discount = 0

            final_amount = subtotal - discount

            invoice_header = ["Invoice ID", "Date","Time", "Customer Name", "Product Name",
                              "Quantity", "Subtotal", "Discount", "Final Amount"]
            invoice_exists = os.path.exists("sale_item.csv")

            with open("sale_item.csv", "a", newline="") as file:
                writer = csv.writer(file)

                if not invoice_exists or os.path.getsize("sale_item.csv") == 0:
                    writer.writerow(invoice_header)

                writer.writerow([invoice_id, date,current_time, customer, ", ".join(product_names),
                                 total_quantity, subtotal, discount, final_amount])

            # Deduct purchased quantity from the latest product stock
            for item in self.cart_items:
                cart_product = item[0]
                quantity = item[1]

                for product in latest_products:
                    if int(product["PID"]) == int(cart_product["PID"]):
                        product["Stock"] = int(product["Stock"]) - quantity
                        break

            # Save updated stock back to products.csv
            product_header = ["PID", "Name", "Category", "Price", "Stock"]

            with open("products.csv", "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=product_header)
                writer.writeheader()
                writer.writerows(latest_products)

            print("\nInvoice Generated Successfully!")
            print("Invoice ID:", invoice_id)
            print("Customer:", customer)
            print("Subtotal:", subtotal)
            print("Discount:", discount)
            print("Final Amount:", final_amount)

            print("\nUpdated Stock:")
            for item in self.cart_items:
                product = item[0]

                for row in latest_products:
                    if int(row["PID"]) == int(product["PID"]):
                        print(product["Name"], ":", row["Stock"])
                        break

            self.cart_items.clear()

        except FileNotFoundError:
            print("Error: Required CSV file not found!")

        except ValueError as e:
            print("Invalid Data:", e)

        except Exception as e:
            print("Error while generating invoice:", e)

def main():
    C1 = Cart()

    print("======INVENTORY MANAGEMENT & INVOICE SYSTEM======")

    while True:
        print("\n1. Add Product")
        print("2. Display Products")
        print("3. Add product to cart")
        print("4. Display Cart")
        print("5. Generate Invoice")
        print("6. Exit")

        try:
            choice = int(input("Enter Choice: "))

            if choice == 1:
                Products.get_product()

            elif choice == 2:
                if not os.path.exists("products.csv"):
                    print("Product File Not Found!")
                else:
                    with open("products.csv", "r", newline="") as file:
                        reader = csv.DictReader(file)

                        for r in reader:
                            print(r)

            elif choice == 3:
                C1.add_product()

            elif choice == 4:
                C1.display_cart()

            elif choice == 5:
                C1.generate_invoice()

            elif choice == 6:
                print("THANK YOU")
                break

            else:
                print("Invalid Choice!")

        except ValueError:
            print("Please Enter a Valid Number!")

if __name__ == "__main__":
    main()
