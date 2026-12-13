import mysql.connector
import csv
from datetime import datetime

try:
    conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="inventory"
    )
except:
    print("Unable to connect the database")
else:
    print("Connection Established")
    mycursor=conn.cursor()

    # mycursor.execute("CREATE DATABASE inventory")
    # mycursor.execute("SHOW DATABASES")
    # for c in mycursor.fetchall():
    #     print(c)

    q='''
    CREATE TABLE products(
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(100),
    price INT,
    stock INT,
    reorder_level INT
    )
    '''

    q2='''
    CREATE TABLE sales(
    sale_id INT PRIMARY KEY,
    sale_date VARCHAR(50),
    customer_name VARCHAR(100),
    subtotal FLOAT,
    discount FLOAT,
    total FLOAT
    )
    '''

    q3='''
    CREATE TABLE sale_items(
    item_id INT PRIMARY KEY,
    sale_id INT,
    product_id INT,
    quantity INT,
    unit_price FLOAT,
    total FLOAT,
    FOREIGN KEY (sale_id) REFERENCES sales(sale_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
    )
    '''

    # mycursor.execute(q)
    # mycursor.execute(q2)
    # mycursor.execute(q3)

    # mycursor.execute("SHOW TABLES")
    # for x in mycursor.fetchall():
    #     print(x)

    products=[]
    cart=[]
    categories=("Accessories","Stationary","Storage")

    def add_product():
        pid=int(input("Enter Product ID: "))

        mycursor.execute("SELECT * FROM products WHERE product_id=%s",(pid,))
        if mycursor.fetchone():
            print("Product ID Already Exist!")
            return

        pname=input("Enter Product Name: ")
        print("Categories:",categories)
        category=input("Enter Category: ")

        if category not in categories:
            print("Invalid Category")
            return

        price=float(input("Enter Price: "))
        if price<=0:
            print("Price must be positive!")
            return

        stock=int(input("Enter Stock Quantity: "))
        if stock<0:
            print("Stock Cannot be negative!")
            return

        reorder=int(input("Enter Reorder Level: "))
        if reorder<0:
            print("Reorder level cannot be negative!")
            return

        product={"id":pid,"Name":pname,"Category":category,"Price":price,"Stock":stock,"Reorder":reorder}
        products.append(product)

        query="""
        INSERT INTO products
        VALUES(%s,%s,%s,%s,%s,%s)
        """
        mycursor.execute(query,(pid,pname,category,price,stock,reorder))
        conn.commit()
        print("Product Added!")
        auto_export_reports()

    def display_products():
        mycursor.execute("SELECT * FROM products")
        for row in mycursor.fetchall():
            print(row)

    def search_product():
        pid=int(input("Enter Product ID: "))
        mycursor.execute("SELECT * FROM products WHERE product_id=%s",(pid,))
        row=mycursor.fetchone()

        if row:
            print(row)
        else:
            print("Product Not Found!")

    def update_product():
        pid=int(input("Enter Product ID: "))
        price=float(input("Enter New Price: "))
        stock=int(input("Enter New Stock: "))

        if price<=0 or stock<0:
            print("Invalid Details!")
            return

        mycursor.execute("""
        UPDATE products
        SET price=%s, stock=%s
        WHERE product_id=%s
        """,(price,stock,pid))

        conn.commit()

        if mycursor.rowcount>0:
            print("Product Updated!")
            auto_export_reports()
        else:
            print("Product Not Found!")

    def delete_product():
        pid=int(input("Enter Product ID: "))

        mycursor.execute(
            "SELECT * FROM sale_items WHERE product_id=%s",(pid,))

        if mycursor.fetchone():
            print("Product Used In Sales. Cannot Delete!")
        else:
            mycursor.execute(
                "DELETE FROM products WHERE product_id=%s",(pid,))
            conn.commit()

            if mycursor.rowcount>0:
                print("Product Deleted!")
                auto_export_reports()
            else:
                print("Product Not Found!")

    def add_to_cart():
        pid=int(input("Enter Product ID: "))

        mycursor.execute(
            "SELECT * FROM products WHERE product_id=%s",(pid,))
        product=mycursor.fetchone()

        if product:
            qty=int(input("Enter Quantity: "))

            if qty<=0:
                print("Invalid Quantity!")
                return

            if qty>product[4]:
                print("Not Enough Stock!")
                return

            found=False

            for item in cart:
                if item["id"]==pid:
                    if item["quantity"]+qty>product[4]:
                        print("Not Enough Stock!")
                        return

                    item["quantity"]+=qty
                    found=True
                    break

            if not found:
                cart.append({
                    "id":product[0],
                    "name":product[1],
                    "price":product[3],
                    "quantity":qty
                })

            print("Product Added To Cart!")

        else:
            print("Product Not Found!")

    def display_cart():
        if not cart:
            print("Cart is Empty!")
            return

        subtotal=0

        print("\n------ CART ------")

        for item in cart:
            total=item["price"]*item["quantity"]
            subtotal+=total

            print("Product ID:",item["id"])
            print("Product Name:",item["name"])
            print("Price:",item["price"])
            print("Quantity:",item["quantity"])
            print("Total:",total)
            print("------------------")

        print("Subtotal:",subtotal)

    def generate_invoice():
        if not cart:
            print("Cart is Empty!")
            return

        subtotal=0

        for item in cart:
            subtotal+=item["price"]*item["quantity"]

        customer=input("Enter Customer Name: ")
        discount=float(input("Enter Discount: "))

        if discount<0 or discount>subtotal:
            print("Invalid Discount!")
            return

        total=subtotal-discount

        try:
            mycursor.execute("SELECT MAX(sale_id) FROM sales")
            sale_id=mycursor.fetchone()[0]

            if sale_id is None:
                sale_id=1
            else:
                sale_id+=1

            sale_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            mycursor.execute("""
            INSERT INTO sales
            VALUES(%s,%s,%s,%s,%s,%s)
            """,(sale_id,sale_date,customer,subtotal,discount,total))

            mycursor.execute("SELECT MAX(item_id) FROM sale_items")
            item_id=mycursor.fetchone()[0]

            if item_id is None:
                item_id=1
            else:
                item_id+=1

            for item in cart:
                mycursor.execute(
                    "SELECT stock FROM products WHERE product_id=%s",
                    (item["id"],))
                stock=mycursor.fetchone()

                if stock is None or item["quantity"]>stock[0]:
                    raise Exception("Not Enough Stock!")

                line_total=item["price"]*item["quantity"]

                mycursor.execute("""
                INSERT INTO sale_items
                VALUES(%s,%s,%s,%s,%s,%s)
                """,(item_id,sale_id,item["id"],item["quantity"],item["price"],line_total))

                mycursor.execute("""
                UPDATE products
                SET stock=stock-%s
                WHERE product_id=%s
                """,(item["quantity"],item["id"]))

                item_id+=1

            conn.commit()
            auto_export_reports()

            print("\n------ INVOICE ------")
            print("Invoice ID:",sale_id)
            print("Date:",sale_date)
            print("Customer:",customer)

            for item in cart:
                print(item["name"]," x ",item["quantity"]," = ",
                item["price"]*item["quantity"])

            print("Subtotal:",subtotal)
            print("Discount:",discount)
            print("Final Amount:",total)
            print("---------------------")
            print("Invoice Generated Successfully!")

            cart.clear()

        except Exception as e:
            conn.rollback()
            print("Invoice Failed:",e)

    def invoice_history():
        mycursor.execute("SELECT * FROM sales")
        rows=mycursor.fetchall()

        if rows:
            print("\n------ INVOICE HISTORY ------")
            for row in rows:
                print(row)
        else:
            print("No Invoice History!")

    def low_stock_report():
        mycursor.execute("""
        SELECT * FROM products
        WHERE stock<=reorder_level
        """)

        rows=mycursor.fetchall()

        if rows:
            print("\n------ LOW STOCK REPORT ------")
            for row in rows:
                print("Product ID:",row[0])
                print("Product Name:",row[1])
                print("Category:",row[2])
                print("Price:",row[3])
                print("Available Stock:",row[4])
                print("Reorder Level:",row[5])
                print("-----------------------------")
        else:
            print("No Low Stock Products!")

    def export_inventory_report():
        try:
            mycursor.execute("""
                SELECT product_id, product_name, category, price, stock, reorder_level
                FROM products
                ORDER BY product_id
            """)
            rows = mycursor.fetchall()

            output_file = "inventory_report.csv"
            with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Product ID", "Name", "Category", "Price",
                    "Stock", "Reorder Level"
                ])
                for row in rows:
                    writer.writerow([
                        row[0], row[1], row[2],
                        f"{float(row[3]):.2f}", row[4], row[5]
                    ])

            print(f"Inventory report exported successfully: {output_file}")
            print(f"Records exported: {len(rows)}")
        except Exception as e:
            print("Inventory CSV export failed:", e)

    def export_sales_report():
        try:
            mycursor.execute("""
                SELECT
                    s.sale_id,
                    s.sale_date,
                    s.customer_name,
                    p.product_name,
                    si.quantity,
                    si.unit_price,
                    si.total AS subtotal,
                    s.discount,
                    s.total AS final_amount
                FROM sales AS s
                INNER JOIN sale_items AS si ON si.sale_id = s.sale_id
                INNER JOIN products AS p ON p.product_id = si.product_id
                ORDER BY s.sale_id, si.item_id
            """)
            rows=mycursor.fetchall()

            output_file="sales_report.csv"
            with open(output_file, "w",newline="",encoding="utf-8-sig") as file:
                writer=csv.writer(file)
                writer.writerow([
                    "Invoice ID","Date","Customer","Product",
                    "Quantity","Unit Price","Subtotal",
                    "Discount","Final Amount"])
                
                for row in rows:
                    writer.writerow([
                        row[0], row[1], row[2], row[3], row[4],
                        f"{float(row[5]):.2f}", f"{float(row[6]):.2f}",
                        f"{float(row[7]):.2f}", f"{float(row[8]):.2f}"])
                    
            print(f"Sales report exported successfully: {output_file}")
            print(f"Records exported: {len(rows)}")
        except Exception as e:
            print("Sales CSV export failed:",e)

    def auto_export_reports():
        export_inventory_report()
        export_sales_report()
    auto_export_reports()

    while True:
        print("=========MENU=========")
        print("1. Add Product")
        print("2. Display Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Add To Cart")
        print("7. Display Cart")
        print("8. Generate Invoice")
        print("9. Invoice History")
        print("10. Low Stock Report")
        print("11. Exit")

        choice=input("Enter Choice: ")

        if choice=="1":
            add_product()
        elif choice=="2":
            display_products()
        elif choice=="3":
            search_product()
        elif choice=="4":
            update_product()
        elif choice=="5":
            delete_product()
        elif choice=="6":
            add_to_cart()
        elif choice=="7":
            display_cart()
        elif choice=="8":
            generate_invoice()
        elif choice=="9":
            invoice_history()
        elif choice=="10":
            low_stock_report()
        elif choice=="11":
            break
        else:
            print("Invalid Choice!")

    mycursor.close()
    conn.close()
