from getpass import getpass

import mysql.connector

INVOICE_QUERY = """
SELECT s.Invoice_ID, s.Invoice_Date,
       CONCAT(c.First_Name, ' ', c.Last_Name),
       p.Product_Name, i.Quantity, i.Unit_Price
FROM Sales_Invoice s
JOIN Customer c ON c.Customer_ID = s.Customer_ID
JOIN Invoice_Item i ON i.Invoice_ID = s.Invoice_ID
JOIN Product p ON p.Product_ID = i.Product_ID
ORDER BY s.Invoice_ID
"""


def main():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("MySQL password: "),
        database="mobile_retailer",
    )
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT Product_Name, Brand, Price, Stock_Quantity FROM Product")
        print("Products:")
        for name, brand, price, stock in cursor.fetchall():
            print(f"  {name} ({brand}) - {price} SAR, stock: {stock}")

        cursor.execute(INVOICE_QUERY)
        print("\nInvoices:")
        for invoice_id, date, customer, product, qty, price in cursor.fetchall():
            print(f"  #{invoice_id} {date} - {customer}: {qty} x {product} @ {price}")
    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    main()
