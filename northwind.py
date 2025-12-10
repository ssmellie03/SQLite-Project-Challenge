import sqlite3

expensive_items = """
SELECT *
FROM Product
ORDER BY UnitPrice DESC
LIMIT 10;"""

avg_hire_age = """
SELECT AVG((julianday(HireDate) - julianday(BirthDate)) / 365.25)
FROM Employee;"""

ten_most_expensive = """
SELECT ProductName, UnitPrice, CompanyName
FROM Product
JOIN Supplier ON Product.SupplierID = Supplier.SupplierID
ORDER BY UnitPrice DESC
LIMIT 10;"""

largest_category = """
SELECT c.CategoryName, COUNT(p.Id) AS product_count
FROM Category c
JOIN Product p
ON p.CategoryId = c.Id
GROUP BY c.Id
ORDER BY product_count DESC
LIMIT 1;
"""

if __name__ == "__main__":
    conn = sqlite3.connect("northwind_small.sqlite3")
    cur = conn.cursor()
    cur.execute(expensive_items)
    print(cur.fetchall())