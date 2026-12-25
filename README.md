# Mobile Retailer DBMS

An interactive store system built with Python, Streamlit and SQLite, based on a university database course project (originally MySQL).

Features: sales dashboard, sales that update stock, product search, adding products and customers, invoice history.

The app adds an `Invoice_Item` table to the original design to link invoices with products.

Demo data is fictional and resets on each new session.

## Run
    pip install -r requirements.txt
    streamlit run app.py
