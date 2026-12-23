CREATE DATABASE IF NOT EXISTS mobile_retailer;
USE mobile_retailer;

CREATE TABLE IF NOT EXISTS Category (
  Category_ID INT PRIMARY KEY,
  Category_Name VARCHAR(60) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS Product (
  Product_ID INT PRIMARY KEY,
  Serial_Number VARCHAR(50) NOT NULL UNIQUE,
  Product_Name VARCHAR(100) NOT NULL,
  Brand VARCHAR(60) NOT NULL,
  Price DECIMAL(10,2) NOT NULL,
  Stock_Quantity INT NOT NULL,
  Category_ID INT NOT NULL,
  FOREIGN KEY (Category_ID) REFERENCES Category(Category_ID)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS Customer (
  Customer_ID INT PRIMARY KEY,
  First_Name VARCHAR(60) NOT NULL,
  Last_Name VARCHAR(60) NOT NULL,
  Phone_Number VARCHAR(20) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS Employee (
  Employee_ID INT PRIMARY KEY,
  Name VARCHAR(100) NOT NULL,
  Phone_Number VARCHAR(20) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS Sales_Invoice (
  Invoice_ID INT PRIMARY KEY,
  Invoice_Date DATE NOT NULL,
  Total_Amount DECIMAL(10,2) NOT NULL,
  Customer_ID INT NOT NULL,
  Employee_ID INT NOT NULL,
  FOREIGN KEY (Customer_ID) REFERENCES Customer(Customer_ID),
  FOREIGN KEY (Employee_ID) REFERENCES Employee(Employee_ID)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS Invoice_Item (
  Invoice_ID INT NOT NULL,
  Product_ID INT NOT NULL,
  Quantity INT NOT NULL,
  Unit_Price DECIMAL(10,2) NOT NULL,
  PRIMARY KEY (Invoice_ID, Product_ID),
  FOREIGN KEY (Invoice_ID) REFERENCES Sales_Invoice(Invoice_ID),
  FOREIGN KEY (Product_ID) REFERENCES Product(Product_ID)
) ENGINE=InnoDB;

-- Sample data
INSERT IGNORE INTO Category VALUES (1,'Phones'),(2,'Accessories');
INSERT IGNORE INTO Product VALUES
  (1,'SN001','Phone A','Brand A',2000,5,1),
  (2,'SN002','Case A','Brand B',50,20,2);
INSERT IGNORE INTO Customer VALUES
  (1,'Ali','Saleh','0500000001'),(2,'Omar','Ahmed','0500000002');
INSERT IGNORE INTO Employee VALUES
  (1,'Khalid','0500000011'),(2,'Saad','0500000012');
INSERT IGNORE INTO Sales_Invoice VALUES
  (1,'2026-12-01',2000,1,1),(2,'2026-12-02',50,2,2);
INSERT IGNORE INTO Invoice_Item VALUES (1,1,1,2000),(2,2,1,50);
