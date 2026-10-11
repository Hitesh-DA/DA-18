SELECT *
FROM dbo.GlobalMart_Sales;

SELECT
    Order_ID,
    Order_Date,
    Customer_Name,
    Country,
    Product_Name,
    Sales,
    Profit
FROM dbo.GlobalMart_Sales;

SELECT DISTINCT Country
FROM dbo.GlobalMart_Sales
ORDER BY Country;

SELECT
    Order_ID,
    Country,
    Product_Name,
    Sales
FROM dbo.GlobalMart_Sales
WHERE Sales > 1000;

SELECT
    Order_ID,
    Product_Name,
    Sales,
    Profit
FROM dbo.GlobalMart_Sales
WHERE Profit < 0;

SELECT TOP 10
    Order_ID,
    Product_Name,
    Country,
    Sales,
    Profit
FROM dbo.GlobalMart_Sales
ORDER BY Sales DESC;

SELECT COUNT(*) AS Total_Records
FROM dbo.GlobalMart_Sales;

SELECT
    SUM(Sales) AS Total_Sales,
    SUM(Cost) AS Total_Cost,
    SUM(Profit) AS Total_Profit
FROM dbo.GlobalMart_Sales;

SELECT
    AVG(Sales) AS Average_Sales,
    AVG(Profit) AS Average_Profit,
    AVG(Customer_Age) AS Average_Customer_Age
FROM dbo.GlobalMart_Sales;

SELECT
    Order_Status,
    COUNT(*) AS Total_Records
FROM dbo.GlobalMart_Sales
GROUP BY Order_Status
ORDER BY Total_Records DESC;

SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM dbo.GlobalMart_Sales
GROUP BY Category
ORDER BY Total_Sales DESC;

SELECT
    Country,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM dbo.GlobalMart_Sales
GROUP BY Country
ORDER BY Total_Sales DESC;

SELECT
    Sales_Channel,
    COUNT(*) AS Total_Transactions,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM dbo.GlobalMart_Sales
GROUP BY Sales_Channel
ORDER BY Total_Sales DESC;

SELECT
    Year,
    Month_Number,
    Month_Name,
    SUM(Sales) AS Total_Sales
FROM dbo.GlobalMart_Sales
GROUP BY
    Year,
    Month_Number,
    Month_Name
ORDER BY
    Year,
    Month_Number;

SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM dbo.GlobalMart_Sales
GROUP BY Category
HAVING SUM(Sales) > 1000000
ORDER BY Total_Sales DESC;

SELECT
    Transaction_ID,
    COUNT(*) AS Duplicate_Count
FROM dbo.GlobalMart_Sales
GROUP BY Transaction_ID
HAVING COUNT(*) > 1;

SELECT
    Order_ID,
    COUNT(*) AS Duplicate_Count
FROM dbo.GlobalMart_Sales
GROUP BY Order_ID
HAVING COUNT(*) > 1;