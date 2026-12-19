import mysql.connector
import csv
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime

cart=[]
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

def add_product():
    win=Toplevel(root)
    win.title("Add Product")
    win.geometry("400x450")

    L1=Label(win,text="Add Product",font=("Calibri",16,"bold"))
    L1.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    L2=Label(win,text="Product ID:")
    L2.grid(row=1,column=0,padx=10,pady=5)
    E1=Entry(win)
    E1.grid(row=1,column=1,padx=10,pady=5)

    L3=Label(win,text="Product Name:")
    L3.grid(row=2,column=0,padx=10,pady=5)
    E2=Entry(win)
    E2.grid(row=2,column=1,padx=10,pady=5)

    L4=Label(win,text="Category:")
    L4.grid(row=3,column=0,padx=10,pady=5)
    C1=ttk.Combobox(win,values=["Accessories","Stationary","Storage"])
    C1.grid(row=3,column=1,padx=10,pady=5)

    L5=Label(win,text="Price:")
    L5.grid(row=4,column=0,padx=10,pady=5)
    E3=Entry(win)
    E3.grid(row=4,column=1,padx=10,pady=5)

    L6=Label(win,text="Stock:")
    L6.grid(row=5,column=0,padx=10,pady=5)
    E4=Entry(win)
    E4.grid(row=5,column=1,padx=10,pady=5)

    L7=Label(win,text="Reorder Level:")
    L7.grid(row=6,column=0,padx=10,pady=5)
    E5=Entry(win)
    E5.grid(row=6,column=1,padx=10,pady=5)

    def save_product():
        try:
            pid=int(E1.get())
            name=E2.get()
            category=C1.get()
            price=float(E3.get())
            stock=int(E4.get())
            reorder=int(E5.get())

            sql="insert into products values(%s,%s,%s,%s,%s,%s)"
            val=(pid,name,category,price,stock,reorder)

            mycursor.execute(sql,val)
            conn.commit()

            messagebox.showinfo("Success","Product Added Successfully!",parent=win)

            E1.delete(0,END)
            E2.delete(0,END)
            C1.set("")
            E3.delete(0,END)
            E4.delete(0,END)
            E5.delete(0,END)

        except mysql.connector.IntegrityError:
            messagebox.showerror("Error","Product ID Already Exists!",parent=win)

        except ValueError:
            messagebox.showerror("Error","Please Enter Valid Values!",parent=win)

        except Exception as e:
            messagebox.showerror("Error",str(e),parent=win)

    B1=Button(win,text="Add Product",font=("Calibri",12,"bold"),command=save_product)
    B1.grid(row=7,column=0,columnspan=2,padx=10,pady=10)

def display_products():
    win=Toplevel(root)
    win.title("Display Products")
    win.geometry("800x450")

    L1=Label(win,text="Product Details",font=("Calibri",16,"bold"))
    L1.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    columns=("Product ID","Product Name","Category","Price","Stock","Reorder Level")

    T1=ttk.Treeview(win,columns=columns,show="headings",height=15)

    T1.heading("Product ID",text="Product ID")
    T1.heading("Product Name",text="Product Name")
    T1.heading("Category",text="Category")
    T1.heading("Price",text="Price")
    T1.heading("Stock",text="Stock")
    T1.heading("Reorder Level",text="Reorder Level")

    T1.column("Product ID",width=80,anchor=CENTER)
    T1.column("Product Name",width=180,anchor=CENTER)
    T1.column("Category",width=120,anchor=CENTER)
    T1.column("Price",width=100,anchor=CENTER)
    T1.column("Stock",width=80,anchor=CENTER)
    T1.column("Reorder Level",width=120,anchor=CENTER)

    T1.grid(row=1,column=0,padx=10,pady=5,sticky="nsew")

    S1=ttk.Scrollbar(win,orient=VERTICAL,command=T1.yview)
    S1.grid(row=1,column=1,sticky="ns",pady=5)
    T1.configure(yscrollcommand=S1.set)

    S2=ttk.Scrollbar(win,orient=HORIZONTAL,command=T1.xview)
    S2.grid(row=2,column=0,sticky="ew",padx=10)
    T1.configure(xscrollcommand=S2.set)

    mycursor.execute("select * from products")
    data=mycursor.fetchall()

    for row in data:
        T1.insert("","end",values=row)

    if not data:
        messagebox.showinfo("Information","No Products Found!",parent=win)

def search_product():
    win=Toplevel(root)
    win.title("Search Product")
    win.geometry("400x300")

    L1=Label(win,text="Search Product ID:",font=("Calibri",12))
    L1.grid(row=0,column=0,padx=10,pady=10)

    E1=Entry(win,font=("Calibri",12))
    E1.grid(row=0,column=1,padx=10,pady=10)

    def search():
        pid=int(E1.get())

        mycursor.execute("select * from products where product_id=%s",(pid,))
        data=mycursor.fetchone()

        if data:
            L2=Label(win,text="Product ID: "+str(data[0]),font=("Calibri",12))
            L2.grid(row=2,column=0,columnspan=2,pady=5)

            L3=Label(win,text="Product Name: "+str(data[1]),font=("Calibri",12))
            L3.grid(row=3,column=0,columnspan=2,pady=5)

            L4=Label(win,text="Category: "+str(data[2]),font=("Calibri",12))
            L4.grid(row=4,column=0,columnspan=2,pady=5)

            L5=Label(win,text="Price: "+str(data[3]),font=("Calibri",12))
            L5.grid(row=5,column=0,columnspan=2,pady=5)

            L6=Label(win,text="Stock: "+str(data[4]),font=("Calibri",12))
            L6.grid(row=6,column=0,columnspan=2,pady=5)

            L7=Label(win,text="Reorder Level: "+str(data[5]),font=("Calibri",12))
            L7.grid(row=7,column=0,columnspan=2,pady=5)

        else:
            messagebox.showerror("Error","Product Not Found!",parent=win)

    B1=Button(win,text="Search Product",font=("Calibri",12,"bold"),command=search)
    B1.grid(row=1,column=0,columnspan=2,padx=10,pady=10)

def update_product():
    win=Toplevel(root)
    win.title("Update Product")
    win.geometry("400x450")

    L1=Label(win,text="Product ID:")
    L1.grid(row=0,column=0,padx=10,pady=10)

    E1=Entry(win)
    E1.grid(row=0,column=1,padx=10,pady=10)

    def search():
        pid=int(E1.get())

        mycursor.execute("select * from products where product_id=%s",(pid,))
        data=mycursor.fetchone()

        if data:
            L2=Label(win,text="Product Name:")
            L2.grid(row=2,column=0,padx=10,pady=5)
            E2=Entry(win)
            E2.grid(row=2,column=1,padx=10,pady=5)
            E2.insert(0,data[1])

            L3=Label(win,text="Category:")
            L3.grid(row=3,column=0,padx=10,pady=5)
            C1=ttk.Combobox(win,values=["Accessories","Stationary","Storage"])
            C1.grid(row=3,column=1,padx=10,pady=5)
            C1.set(data[2])

            L4=Label(win,text="Price:")
            L4.grid(row=4,column=0,padx=10,pady=5)
            E3=Entry(win)
            E3.grid(row=4,column=1,padx=10,pady=5)
            E3.insert(0,data[3])

            L5=Label(win,text="Stock:")
            L5.grid(row=5,column=0,padx=10,pady=5)
            E4=Entry(win)
            E4.grid(row=5,column=1,padx=10,pady=5)
            E4.insert(0,data[4])

            L6=Label(win,text="Reorder Level:")
            L6.grid(row=6,column=0,padx=10,pady=5)
            E5=Entry(win)
            E5.grid(row=6,column=1,padx=10,pady=5)
            E5.insert(0,data[5])

            def update():
                try:
                    sql="update products set product_name=%s,category=%s,price=%s,stock=%s,reorder_level=%s where product_id=%s"
                    val=(E2.get(),C1.get(),float(E3.get()),int(E4.get()),int(E5.get()),pid)

                    mycursor.execute(sql,val)
                    conn.commit()

                    messagebox.showinfo("Success","Product Updated Successfully!",parent=win)

                except ValueError:
                    messagebox.showerror("Error","Please Enter Valid Values!",parent=win)

                except Exception as e:
                    messagebox.showerror("Error",str(e),parent=win)

            B2=Button(win,text="Update Product",font=("Calibri",12,"bold"),command=update)
            B2.grid(row=7,column=0,columnspan=2,padx=10,pady=10)

        else:
            messagebox.showerror("Error","Product Not Found!",parent=win)

    B1=Button(win,text="Search Product",font=("Calibri",12,"bold"),command=search)
    B1.grid(row=1,column=0,columnspan=2,padx=10,pady=10)

def delete_product():
    win=Toplevel(root)
    win.title("Delete Product")
    win.geometry("400x200")

    L1=Label(win,text="Product ID:",font=("Calibri",12))
    L1.grid(row=0,column=0,padx=10,pady=10)

    E1=Entry(win,font=("Calibri",12))
    E1.grid(row=0,column=1,padx=10,pady=10)

    def delete():
        try:
            pid=int(E1.get())

            mycursor.execute("select * from products where product_id=%s",(pid,))
            data=mycursor.fetchone()

            if data:
                ans=messagebox.askyesno("Confirm","Do you want to delete this product?",parent=win)

                if ans:
                    mycursor.execute("delete from products where product_id=%s",(pid,))
                    conn.commit()

                    messagebox.showinfo("Success","Product Deleted Successfully!",parent=win)
                    E1.delete(0,END)
            else:
                messagebox.showerror("Error","Product Not Found!",parent=win)

        except ValueError:
            messagebox.showerror("Error","Please Enter Valid Product ID!",parent=win)

        except mysql.connector.IntegrityError:
            messagebox.showerror("Error","Product is linked with sales records!",parent=win)

        except Exception as e:
            messagebox.showerror("Error",str(e),parent=win)

    B1=Button(win,text="Delete Product",font=("Calibri",12,"bold"),command=delete)
    B1.grid(row=1,column=0,columnspan=2,padx=10,pady=10)

def low_stock_report():
    win=Toplevel(root)
    win.title("Low Stock Report")
    win.geometry("700x400")

    L1=Label(win,text="Low Stock Report",font=("Calibri",16,"bold"))
    L1.grid(row=0,column=0,padx=10,pady=10)

    mycursor.execute("select * from products where stock<=reorder_level")
    data=mycursor.fetchall()

    for i,row in enumerate(data):
        L=Label(win,text=str(row[0])+", "+str(row[1])+", "+str(row[2])+", "+str(row[3])+", "+str(row[4])+", "+str(row[5]),font=("Calibri",12,"bold"))
        L.grid(row=1+i,column=0,padx=10,pady=5)

    if not data:
        L2=Label(win,text="No Low Stock Products",font=("Calibri",12))
        L2.grid(row=1,column=0,padx=10,pady=10)

def inventory_summary():
    win=Toplevel(root)
    win.title("Inventory Summary")
    win.geometry("400x300")

    mycursor.execute("select count(*),sum(stock),sum(price*stock) from products")
    data=mycursor.fetchone()

    L1=Label(win,text="Inventory Summary",font=("Calibri",16,"bold"))
    L1.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    L2=Label(win,text="Total Products: "+str(data[0]),font=("Calibri",12))
    L2.grid(row=1,column=0,padx=10,pady=10)

    L3=Label(win,text="Total Stock: "+str(data[1]),font=("Calibri",12))
    L3.grid(row=2,column=0,padx=10,pady=10)

    L4=Label(win,text="Total Inventory Value: Rs. "+str(data[2]),font=("Calibri",12))
    L4.grid(row=3,column=0,padx=10,pady=10)

def add_to_cart():
    win=Toplevel(root)
    win.title("Add To Cart")
    win.geometry("400x300")

    L1=Label(win,text="Product ID:",font=("Calibri",12))
    L1.grid(row=0,column=0,padx=10,pady=10)

    E1=Entry(win,font=("Calibri",12))
    E1.grid(row=0,column=1,padx=10,pady=10)

    L2=Label(win,text="Quantity:",font=("Calibri",12))
    L2.grid(row=1,column=0,padx=10,pady=10)

    E2=Entry(win,font=("Calibri",12))
    E2.grid(row=1,column=1,padx=10,pady=10)

    def add():
        try:
            pid=int(E1.get())
            qty=int(E2.get())

            mycursor.execute("select * from products where product_id=%s",(pid,))
            data=mycursor.fetchone()

            if data:
                found=False

                for item in cart:
                    if item[0]==pid:
                        if item[1]+qty<=data[4]:
                            item[1]=item[1]+qty
                            found=True
                        else:
                            messagebox.showerror("Error","Insufficient Stock!",parent=win)
                            return
                        break

                if found==False:
                    if qty>0 and qty<=data[4]:
                        cart.append([pid,qty])
                    else:
                        messagebox.showerror("Error","Invalid Quantity or Insufficient Stock!",parent=win)
                        return

                messagebox.showinfo("Success","Product Added To Cart!",parent=win)

                E1.delete(0,END)
                E2.delete(0,END)

            else:
                messagebox.showerror("Error","Product Not Found!",parent=win)

        except ValueError:
            messagebox.showerror("Error","Please Enter Valid Values!",parent=win)

        except Exception as e:
            messagebox.showerror("Error",str(e),parent=win)
    B1=Button(win,text="Add",font=("Calibri",12,"bold"),bg="#059669",fg="white",width=15,command=add)
    B1.grid(row=2,column=1,padx=10,pady=10)

def display_cart():
    win=Toplevel(root)
    win.title("Display Cart")
    win.resizable(False,False)

    L1=Label(win,text="Shopping Cart",font=("Calibri",20,"bold"))
    L1.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    if len(cart)==0:
        L2=Label(win,text="Cart is Empty",font=("Calibri",14))
        L2.grid(row=1,column=0,padx=10,pady=10)
        return

    total=0

    for i,item in enumerate(cart):
        mycursor.execute("select * from products where product_id=%s",(item[0],))
        data=mycursor.fetchone()

        if data:
            amount=data[3]*item[1]
            total=total+amount

            L=Label(win,text="Product ID: "+str(data[0])+
                    ", Name: "+data[1]+
                    ", Quantity: "+str(item[1])+
                    ", Price: "+str(data[3])+
                    ", Total: "+str(amount),
                    font=("Calibri",12))
            L.grid(row=i+1,column=0,padx=10,pady=5)

    L2=Label(win,text="Grand Total: "+str(total),font=("Calibri",14,"bold"))
    L2.grid(row=len(cart)+1,column=0,padx=10,pady=10)

def remove_cart_product():
    win=Toplevel(root)
    win.title("Remove Product From Cart")
    win.geometry("400x200")
    win.resizable(False,False)

    L1=Label(win,text="Enter Product ID:",font=("Calibri",12))
    L1.grid(row=0,column=0,padx=10,pady=10)

    E1=Entry(win,font=("Calibri",12))
    E1.grid(row=0,column=1,padx=10,pady=10)

    def remove():
        try:
            pid=int(E1.get())
            found=False

            for item in cart:
                if item[0]==pid:
                    ans=messagebox.askyesno("Confirm","Remove this product from cart?",parent=win)
                    if ans:
                        cart.remove(item)
                        messagebox.showinfo("Success","Product Removed From Cart!",parent=win)
                        win.destroy()
                    found=True
                    break

            if found==False:
                messagebox.showerror("Error","Product Not Found In Cart!",parent=win)

        except ValueError:
            messagebox.showerror("Error","Please Enter Valid Product ID!",parent=win)

    B1=Button(win,text="Remove Product",font=("Calibri",12,"bold"),command=remove)
    B1.grid(row=1,column=0,columnspan=2,padx=10,pady=10)

def generate_invoice():
    win=Toplevel(root)
    win.title("Generate Invoice")
    win.resizable(False,False)

    L1=Label(win,text="Generate Invoice",font=("Calibri",20,"bold"))
    L1.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    L2=Label(win,text="Enter Customer Name:",font=("Calibri",14))
    L2.grid(row=1,column=0,padx=10,pady=10)

    E1=Entry(win,font=("Calibri",14))
    E1.grid(row=1,column=1,padx=10,pady=10)

    def generate():
        try:
            name=E1.get().strip()

            if name=="":
                messagebox.showerror("Error","Please Enter Customer Name!",parent=win)
                return

            if len(cart)==0:
                messagebox.showerror("Error","Cart is Empty!",parent=win)
                return

            subtotal=0
            items=[]

            for item in cart:
                mycursor.execute("select * from products where product_id=%s",(item[0],))
                data=mycursor.fetchone()

                if data:
                    pid=data[0]
                    pname=data[1]
                    price=data[3]
                    qty=item[1]

                    if qty<=0 or qty>data[4]:
                        messagebox.showerror("Error","Insufficient Stock!",parent=win)
                        return

                    amount=price*qty
                    subtotal=subtotal+amount

                    items.append([pid,pname,qty,price,amount])

            if subtotal>=1000:
                discount=subtotal*5/100
            else:
                discount=0

            final=subtotal-discount

            mycursor.execute("select max(sale_id) from sales")
            data=mycursor.fetchone()

            if data[0]==None:
                sale_id=1
            else:
                sale_id=data[0]+1

            date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            mycursor.execute(
            "insert into sales values(%s,%s,%s,%s,%s,%s)",
            (sale_id,date,name,subtotal,discount,final))

            mycursor.execute("select max(item_id) from sale_items")
            data=mycursor.fetchone()

            if data[0]==None:
                item_id=1
            else:
                item_id=data[0]+1

            for item in items:
                mycursor.execute(
                "insert into sale_items values(%s,%s,%s,%s,%s,%s)",
                (item_id,sale_id,item[0],item[2],item[3],item[4]))

                mycursor.execute(
                "update products set stock=stock-%s where product_id=%s",
                (item[2],item[0]))

                item_id=item_id+1

            conn.commit()

            invoice=Toplevel(root)
            invoice.title("Invoice")
            invoice.resizable(False,False)

            L=Label(invoice,text="RETAIL INVOICE",font=("Calibri",20,"bold"))
            L.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

            L=Label(invoice,text="Invoice ID: "+str(sale_id),font=("Calibri",12))
            L.grid(row=1,column=0,padx=10,pady=5)

            L=Label(invoice,text="Customer Name: "+name,font=("Calibri",12))
            L.grid(row=2,column=0,padx=10,pady=5)

            L=Label(invoice,text="Date: "+date,font=("Calibri",12))
            L.grid(row=3,column=0,padx=10,pady=5)

            for i,item in enumerate(items):
                L=Label(invoice,text=item[1]+
                        " | Quantity: "+str(item[2])+
                        " | Price: "+str(item[3])+
                        " | Total: "+str(item[4]),
                        font=("Calibri",12))
                L.grid(row=i+4,column=0,padx=10,pady=5)

            row=len(items)+4

            L=Label(invoice,text="Subtotal: Rs. "+str(subtotal),font=("Calibri",12))
            L.grid(row=row,column=0,padx=10,pady=5)

            L=Label(invoice,text="Discount: Rs. "+str(discount),font=("Calibri",12))
            L.grid(row=row+1,column=0,padx=10,pady=5)

            L=Label(invoice,text="Final Amount: Rs. "+str(final),font=("Calibri",14,"bold"))
            L.grid(row=row+2,column=0,padx=10,pady=10)

            cart.clear()

            messagebox.showinfo("Success","Invoice Generated Successfully!",parent=win)
            win.destroy()

        except Exception as e:
            conn.rollback()
            messagebox.showerror("Error",str(e),parent=win)

    B1=Button(win,text="Generate Invoice",font=("Calibri",12,"bold"),command=generate)
    B1.grid(row=2,column=0,columnspan=2,padx=10,pady=10)

def sales_report():
    win=Toplevel(root)
    win.title("Sales Report")
    win.resizable(False,False)

    L1=Label(win,text="Sales Report",font=("Calibri",20,"bold"))
    L1.grid(row=0,column=0,padx=10,pady=10)

    mycursor.execute("select * from sales")
    data=mycursor.fetchall()

    if len(data)==0:
        L2=Label(win,text="No Sales Records Found",font=("Calibri",14))
        L2.grid(row=1,column=0,padx=10,pady=10)
        return

    for i,row in enumerate(data):
        L=Label(win,text="Invoice ID: "+str(row[0])+
                ", Date: "+str(row[1])+
                ", Customer: "+str(row[2])+
                ", Subtotal: "+str(row[3])+
                ", Discount: "+str(row[4])+
                ", Final Amount: "+str(row[5]),
                font=("Calibri",12))
        L.grid(row=i+1,column=0,padx=10,pady=5)

def invoice_history():
    win=Toplevel(root)
    win.title("Invoice History")
    win.resizable(False,False)

    L1=Label(win,text="Invoice History",font=("Calibri",20,"bold"))
    L1.grid(row=0,column=0,padx=10,pady=10)

    mycursor.execute("select * from sales order by sale_id desc")
    data=mycursor.fetchall()

    if len(data)==0:
        L2=Label(win,text="No Invoice History Found",font=("Calibri",14))
        L2.grid(row=1,column=0,padx=10,pady=10)
        return

    for i,row in enumerate(data):
        L=Label(win,text="Invoice ID: "+str(row[0])+
                ", Date: "+str(row[1])+
                ", Customer: "+str(row[2])+
                ", Subtotal: "+str(row[3])+
                ", Discount: "+str(row[4])+
                ", Final Amount: "+str(row[5]),
                font=("Calibri",12))
        L.grid(row=i+1,column=0,padx=10,pady=5)

def export_csv():
    try:
        mycursor.execute("select * from products")
        data=mycursor.fetchall()

        with open("products_export.csv","w",newline="",encoding="utf-8") as file:
            writer=csv.writer(file)
            writer.writerow(["Product ID","Product Name","Category","Price","Stock","Reorder Level"])
            writer.writerows(data)

        mycursor.execute("select * from sales")
        data=mycursor.fetchall()

        with open("sales_export.csv","w",newline="",encoding="utf-8") as file:
            writer=csv.writer(file)
            writer.writerow(["Sale ID","Sale Date","Customer Name","Subtotal","Discount","Total"])
            writer.writerows(data)

        mycursor.execute("select * from sale_items")
        data=mycursor.fetchall()

        with open("sale_items_export.csv","w",newline="",encoding="utf-8") as file:
            writer=csv.writer(file)
            writer.writerow(["Item ID","Sale ID","Product ID","Quantity","Unit Price","Total"])
            writer.writerows(data)

        messagebox.showinfo("Success","CSV Export Successfully!\n\nFiles created:\nproducts_export.csv\nsales_export.csv\nsale_items_export.csv",parent=root)

    except Exception as e:
        messagebox.showerror("Error",str(e),parent=root)


def dashboard():
    L1=Label(root,text="RETAIL MANAGEMENT DASHBOARD",
             font=("Calibri",20,"bold"))
    L1.grid(row=0,column=0,columnspan=2,padx=20,pady=15)

    mycursor.execute("select count(*) from products")
    product_count=mycursor.fetchone()[0]

    mycursor.execute("select ifnull(sum(stock),0) from products")
    stock_units=mycursor.fetchone()[0]

    today=datetime.now().strftime("%Y-%m-%d")

    mycursor.execute("select ifnull(sum(total),0) from sales where sale_date like %s",(today+"%",))
    sales_today=mycursor.fetchone()[0]

    mycursor.execute("select count(*) from sales")
    invoice_count=mycursor.fetchone()[0]

    mycursor.execute("select count(*) from products where stock<=reorder_level")
    low_stock=mycursor.fetchone()[0]

    L2=Label(root,text="Product Count",font=("Calibri",14,"bold"))
    L2.grid(row=1,column=0,padx=20,pady=10)

    L3=Label(root,text=str(product_count),font=("Calibri",18,"bold"))
    L3.grid(row=2,column=0,padx=20,pady=5)

    L4=Label(root,text="Stock Units",font=("Calibri",14,"bold"))
    L4.grid(row=1,column=1,padx=20,pady=10)

    L5=Label(root,text=str(stock_units),font=("Calibri",18,"bold"))
    L5.grid(row=2,column=1,padx=20,pady=5)

    L6=Label(root,text="Sales Today",font=("Calibri",14,"bold"))
    L6.grid(row=3,column=0,padx=20,pady=10)

    L7=Label(root,text="Rs. "+str(sales_today),font=("Calibri",18,"bold"))
    L7.grid(row=4,column=0,padx=20,pady=5)

    L8=Label(root,text="Invoice Count",font=("Calibri",14,"bold"))
    L8.grid(row=3,column=1,padx=20,pady=10)

    L9=Label(root,text=str(invoice_count),font=("Calibri",18,"bold"))
    L9.grid(row=4,column=1,padx=20,pady=5)

    L10=Label(root,text="Low-Stock Alerts",font=("Calibri",14,"bold"))
    L10.grid(row=5,column=0,columnspan=2,padx=20,pady=10)

    L11=Label(root,text=str(low_stock),font=("Calibri",18,"bold"))
    L11.grid(row=6,column=0,columnspan=2,padx=20,pady=5)

def refresh_dashboard():
    for widget in root.winfo_children():
        widget.destroy()

    dashboard()

    B12=Button(root,text="MENU",font=("Calibri",14,"bold"),command=menu)
    B12.grid(row=7,column=0,padx=10,pady=15)

    B13=Button(root,text="REFRESH",font=("Calibri",14,"bold"),
               bg="#059669",fg="white",command=refresh_dashboard)
    B13.grid(row=7,column=1,padx=10,pady=15)

def menu():
    win=Toplevel(root)
    win.title("RETAIL INVENTORY - MENU")
    win.geometry("600x620")

    win.configure(bg="#F1F5F9")

    L1=Label(win,text="RETAIL INVENTORY",font=("Calibri",22,"bold"),
             bg="#0F172A",fg="white",padx=10,pady=15)
    L1.grid(row=0,column=0,columnspan=2,sticky="ew",padx=0,pady=(0,5))

    L2=Label(win,text="Choose an operation",font=("Calibri",12),
             bg="#F1F5F9",fg="#475569")
    L2.grid(row=1,column=0,columnspan=2,pady=(8,12))

    def menu_button(text,row,column,command,color="#2563EB"):
        B=Button(win,text=text,font=("Calibri",12,"bold"),
                 bg=color,fg="white",activebackground="#1D4ED8",
                 activeforeground="white",relief="flat",bd=0,
                 width=24,height=2,cursor="hand2",command=command)
        B.grid(row=row,column=column,padx=12,pady=7,sticky="ew")

    menu_button("1. Add Product",2,0,add_product)
    menu_button("2. Display Products",2,1,display_products)
    menu_button("3. Search Product",3,0,search_product)
    menu_button("4. Update Product",3,1,update_product)
    menu_button("5. Delete Product",4,0,delete_product,color="#DC2626")
    menu_button("6. Add To Cart",4,1,add_to_cart,color="#059669")
    menu_button("7. Display Cart",5,0,display_cart,color="#059669")
    menu_button("8. Generate Invoice",5,1,generate_invoice,color="#059669")
    menu_button("9. Invoice History",6,0,invoice_history)
    menu_button("10. Low Stock Report",6,1,low_stock_report,color="#D97706")
    menu_button("12. CSV Export",7,0,export_csv,color="#7C3AED")
    menu_button("13. Remove Cart Product",7,1,remove_cart_product,color="#DC2626")

    B11=Button(win,text="11. EXIT",font=("Calibri",12,"bold"),
               bg="#334155",fg="white",activebackground="#1E293B",
               activeforeground="white",relief="flat",bd=0,
               width=24,height=2,cursor="hand2",command=root.destroy)
    B11.grid(row=8,column=0,columnspan=2,padx=12,pady=(10,15))

    win.grid_columnconfigure(0,weight=1)
    win.grid_columnconfigure(1,weight=1)


root=Tk()
root.title("RETAIL INVENTORY MANAGEMENT SYSTEM")
# root.geometry("600x400")
root.resizable(True,True)

# Modern background theme for dashboard and all function windows
root.configure(bg="#F1F5F9")
root.option_add("*Background", "#0067CE")
root.option_add("*Label.Background", "#F1F5F9")
root.option_add("*Label.Foreground", "#0F172A")
root.option_add("*Button.Background", "#2563EB")
root.option_add("*Button.Foreground", "white")
root.option_add("*Button.ActiveBackground", "#1D4ED8")
root.option_add("*Button.ActiveForeground", "white")
root.option_add("*Entry.Background", "white")
root.option_add("*Entry.Foreground", "#0F172A")
root.option_add("*Toplevel.Background", "#F1F5F9")

style=ttk.Style()
style.configure("Treeview",background="white",foreground="#0043DF",
                rowheight=28,fieldbackground="dark blue")
style.configure("Treeview.Heading",background="#4B4A77",foreground="dark green",
                font=("Calibri",10,"bold"))
style.configure("TCombobox",fieldbackground="white",background="#E2E8F0",
                foreground="#0F172A")

dashboard()

B12=Button(root,text="MENU",font=("Calibri",14,"bold"),command=menu)
B12.grid(row=7,column=0,padx=10,pady=15)

B13=Button(root,text="REFRESH",font=("Calibri",14,"bold"),
           bg="#059669",fg="white",command=refresh_dashboard)
B13.grid(row=7,column=1,padx=10,pady=15)

root.mainloop()
