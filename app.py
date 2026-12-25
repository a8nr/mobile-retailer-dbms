import sqlite3
from datetime import date
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Mobile Retailer", page_icon="📱", layout="wide")

SCHEMA = """
CREATE TABLE Category(Category_ID INTEGER PRIMARY KEY, Category_Name TEXT NOT NULL);
CREATE TABLE Product(Product_ID INTEGER PRIMARY KEY, Serial_Number TEXT NOT NULL UNIQUE,
 Product_Name TEXT NOT NULL, Brand TEXT NOT NULL, Price REAL NOT NULL CHECK(Price>=0),
 Stock_Quantity INTEGER NOT NULL CHECK(Stock_Quantity>=0),
 Category_ID INTEGER NOT NULL REFERENCES Category);
CREATE TABLE Customer(Customer_ID INTEGER PRIMARY KEY, First_Name TEXT NOT NULL,
 Last_Name TEXT NOT NULL, Phone_Number TEXT NOT NULL UNIQUE);
CREATE TABLE Employee(Employee_ID INTEGER PRIMARY KEY, Name TEXT NOT NULL,
 Phone_Number TEXT NOT NULL UNIQUE);
CREATE TABLE Sales_Invoice(Invoice_ID INTEGER PRIMARY KEY, Invoice_Date TEXT NOT NULL,
 Total_Amount REAL NOT NULL, Customer_ID INTEGER NOT NULL REFERENCES Customer,
 Employee_ID INTEGER NOT NULL REFERENCES Employee);
CREATE TABLE Invoice_Item(Invoice_ID INTEGER NOT NULL REFERENCES Sales_Invoice,
 Product_ID INTEGER NOT NULL REFERENCES Product, Quantity INTEGER NOT NULL CHECK(Quantity>0),
 Unit_Price REAL NOT NULL, PRIMARY KEY(Invoice_ID, Product_ID));
INSERT INTO Category VALUES (1,'Phones'),(2,'Accessories');
INSERT INTO Product VALUES (1,'SN001','Phone A','Brand A',2000,5,1),(2,'SN002','Case A','Brand B',50,20,2);
INSERT INTO Customer VALUES (1,'Ali','Saleh','0500000001'),(2,'Omar','Ahmed','0500000002');
INSERT INTO Employee VALUES (1,'Khalid','0500000011'),(2,'Saad','0500000012');
INSERT INTO Sales_Invoice VALUES (1,'2026-12-01',2000,1,1),(2,'2026-12-02',50,2,2);
INSERT INTO Invoice_Item VALUES (1,1,1,2000),(2,2,1,50);
"""

# Each visitor gets a private in-memory copy, so a public demo stays clean.
if "db" not in st.session_state:
    con = sqlite3.connect(":memory:", check_same_thread=False)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    st.session_state.db = con
db = st.session_state.db

def table(sql):
    return pd.read_sql(sql, db)

def save(sql, args, message):
    if any(isinstance(a, str) and not a.strip() for a in args):
        st.error("Fill in all fields.")
        return
    try:
        with db:
            db.execute(sql, args)
        st.session_state.flash = message
        st.rerun()
    except sqlite3.IntegrityError:
        st.error("This serial number or phone number already exists.")

def sell(customer, employee, product, qty):
    with db:
        price = db.execute("SELECT Price FROM Product WHERE Product_ID=?", (product,)).fetchone()[0]
        db.execute("UPDATE Product SET Stock_Quantity=Stock_Quantity-? WHERE Product_ID=?", (qty, product))
        inv = db.execute("INSERT INTO Sales_Invoice VALUES (NULL,?,?,?,?)",
                         (date.today().isoformat(), price * qty, customer, employee)).lastrowid
        db.execute("INSERT INTO Invoice_Item VALUES (?,?,?,?)", (inv, product, qty, price))
    return inv

def pick(label, sql):
    rows = dict(db.execute(sql).fetchall())
    return st.selectbox(label, list(rows), format_func=rows.get)

st.title("📱 Mobile Retailer")
if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"))

dash, sale, products, people, invoices = st.tabs(["Dashboard", "New sale", "Products", "People", "Invoices"])

with dash:
    total, count = db.execute("SELECT COALESCE(SUM(Total_Amount),0), COUNT(*) FROM Sales_Invoice").fetchone()
    units = db.execute("SELECT COALESCE(SUM(Stock_Quantity),0) FROM Product").fetchone()[0]
    a, b, c = st.columns(3)
    a.metric("Total sales (SAR)", f"{total:,.0f}")
    b.metric("Invoices", count)
    c.metric("Units in stock", units)
    st.subheader("Stock by product")
    st.bar_chart(table("SELECT Product_Name, Stock_Quantity FROM Product"), x="Product_Name", y="Stock_Quantity")

with sale:
    customer = pick("Customer", "SELECT Customer_ID, First_Name||' '||Last_Name FROM Customer")
    employee = pick("Employee", "SELECT Employee_ID, Name FROM Employee")
    product = pick("Product", "SELECT Product_ID, Product_Name||' - '||Price||' SAR' FROM Product WHERE Stock_Quantity>0")
    if product is None:
        st.info("Nothing in stock. Add products first.")
    else:
        stock, price = db.execute("SELECT Stock_Quantity, Price FROM Product WHERE Product_ID=?", (product,)).fetchone()
        qty = st.number_input(f"Quantity ({stock} available)", 1, stock, 1)
        st.write(f"Total: **{price * qty:,.2f} SAR**")
        if st.button("Complete sale", type="primary"):
            inv = sell(customer, employee, product, qty)
            st.session_state.flash = f"Sale saved as invoice #{inv}."
            st.rerun()

with products:
    q = st.text_input("Search by name or brand").lower()
    df = table("SELECT Product_Name, Brand, Category_Name, Serial_Number, Price, Stock_Quantity "
               "FROM Product JOIN Category USING(Category_ID)")
    match = (df.Product_Name + " " + df.Brand).str.lower().str.contains(q, regex=False)
    st.dataframe(df[match], hide_index=True)
    with st.form("product", clear_on_submit=True):
        st.subheader("Add product")
        name, brand, serial = st.text_input("Name"), st.text_input("Brand"), st.text_input("Serial number")
        price = st.number_input("Price (SAR)", 0.0, step=50.0)
        stock = st.number_input("Stock", 0, step=1)
        cat = pick("Category", "SELECT * FROM Category")
        if st.form_submit_button("Add product"):
            save("INSERT INTO Product VALUES (NULL,?,?,?,?,?,?)",
                 (serial, name, brand, price, stock, cat), "Product added.")

with people:
    st.subheader("Customers")
    st.dataframe(table("SELECT * FROM Customer"), hide_index=True)
    with st.form("customer", clear_on_submit=True):
        first, last, phone = st.text_input("First name"), st.text_input("Last name"), st.text_input("Phone")
        if st.form_submit_button("Add customer"):
            save("INSERT INTO Customer VALUES (NULL,?,?,?)", (first, last, phone), "Customer added.")
    st.subheader("Employees")
    st.dataframe(table("SELECT * FROM Employee"), hide_index=True)

with invoices:
    st.dataframe(table("""SELECT s.Invoice_ID, s.Invoice_Date, c.First_Name||' '||c.Last_Name AS Customer,
        e.Name AS Employee, p.Product_Name, i.Quantity, s.Total_Amount
        FROM Sales_Invoice s JOIN Customer c USING(Customer_ID) JOIN Employee e USING(Employee_ID)
        JOIN Invoice_Item i USING(Invoice_ID) JOIN Product p USING(Product_ID)
        ORDER BY s.Invoice_ID DESC"""), hide_index=True)
