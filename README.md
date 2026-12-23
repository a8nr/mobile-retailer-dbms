# Mobile Retailer DBMS

A database for a mobile phone retail store, built with MySQL and Python. It started as an individual project for the CSCE 351 Database Systems course at the University of Hail.

## Schema

```mermaid
erDiagram
    CATEGORY ||--o{ PRODUCT : contains
    CUSTOMER ||--o{ SALES_INVOICE : makes
    EMPLOYEE ||--o{ SALES_INVOICE : processes
    SALES_INVOICE ||--o{ INVOICE_ITEM : has
    PRODUCT ||--o{ INVOICE_ITEM : "appears in"
```

## Files

- `schema.sql`: tables and sample data
- `queries.sql`: example JOIN and aggregate queries
- `main.py`: prints products and invoices

## How to run

1. Run `schema.sql` in MySQL Workbench.
2. `pip install -r requirements.txt`
3. `python main.py`
