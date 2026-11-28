# Relational Databases and SQL Analytics

A relational database organizes data into tables containing rows and columns. A primary key uniquely identifies a row. A foreign key references a primary key in another table and makes relationships between tables explicit. For example, an Orders table may have CustomerID referring to Customers.CustomerID.

A SQL INNER JOIN returns only matching rows across joined tables. A LEFT JOIN keeps all rows from the left table and fills missing right-side fields with NULL. WHERE filters input rows before grouping, while HAVING filters aggregated groups. GROUP BY can calculate total sales by city or category. ORDER BY sorts the final results.

Window functions compute values across related rows while retaining individual records. For example, ROW_NUMBER() OVER (PARTITION BY City ORDER BY Sales DESC) ranks purchases within each city. Normalization reduces repeated data and update anomalies: in a star schema, dimension tables store descriptions and a fact table records measurable events.
