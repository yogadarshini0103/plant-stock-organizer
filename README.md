# plant-stock-organizer
🌿 Plant Stock Organizer

A simple Python + MySQL project to manage the stock of a gardening business.
You can add, view, update, search and delete plants from a easy menu in the terminal.

✨ Features

• ➕ Add a new plant (ID, name, type, stock, price, sold status)
• 👀 View all plants
• ✏️ Update stock, price and sold status
• 🔍 Search plants by name
• 🗑️ Delete a plant
• 🛡️ Safe database queries (no SQL injection)

🛠️ Technologies Used

• Python 3
• MySQL
• mysql-connector-python

📦 How to Run

1. Install Python and MySQL on your computer.
2. Install the connector:
pip install mysql-connector-python
3. Create the database and table by running setup.sql in MySQL.
4. Run the program:
python plant_stock_organizer.py
5. Type your MySQL password when asked.

🗂️ Database Table: plants

Column
Type
Meaning
id
INT
Unique plant ID
name
VARCHAR
Plant name
type
VARCHAR
Fruit / Vegetable / Flower
stock
INT
Number of plants in stock
price
DECIMAL
Price of one plant
sold
TINYINT
1 = Sold, 0 = Not sold
