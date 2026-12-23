USE mobile_retailer;

-- Invoices with customer and employee names
SELECT s.Invoice_ID, s.Invoice_Date,
       CONCAT(c.First_Name,' ',c.Last_Name) AS Customer,
       e.Name AS Employee, s.Total_Amount
FROM Sales_Invoice s
JOIN Customer c ON c.Customer_ID = s.Customer_ID
JOIN Employee e ON e.Employee_ID = s.Employee_ID
ORDER BY s.Invoice_ID;

-- Items sold in each invoice
SELECT i.Invoice_ID, p.Product_Name, i.Quantity, i.Unit_Price,
       i.Quantity * i.Unit_Price AS Line_Total
FROM Invoice_Item i
JOIN Product p ON p.Product_ID = i.Product_ID
ORDER BY i.Invoice_ID;

-- Total sales per category
SELECT cat.Category_Name, SUM(i.Quantity * i.Unit_Price) AS Sales
FROM Invoice_Item i
JOIN Product p ON p.Product_ID = i.Product_ID
JOIN Category cat ON cat.Category_ID = p.Category_ID
GROUP BY cat.Category_ID, cat.Category_Name;
