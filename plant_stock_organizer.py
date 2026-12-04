import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password_here",  # replace with your MySQL password
    database="gardening__business"
)
cursor = db.cursor()


def add_plant():
    id = int(input("Enter plant ID: "))
    name = input("Enter plant name: ")
    plant_type = input("Enter plant type (Fruit/Vegetable/Flower): ")
    stock = int(input("Enter stock quantity: "))
    price = float(input("Enter plant price: "))
    sold = int(input("Is the plant sold? (1 for Yes, 0 for No): "))
    query = "insert into plants (id, name, type, stock, price, sold) values ({}, '{}', '{}', {}, {}, {})".format(id, name, plant_type, stock, price, sold)
    cursor.execute(query)
    db.commit()
    print("Plant added successfully!")


def view_plants():
    cursor.execute("select * from plants")
    plants = cursor.fetchall()
    print("Available Plants:")
    if not plants:  # Check if the list is empty
        print("No plants available.")
    else:
        for plant_id, name, plant_type, stock, price, sold in plants:
            sold_status = "Sold" if sold else "Not Sold"
            print("ID:", plant_id, "Name:", name, "Type:", plant_type, "Stock:", stock, "Price:", price, "Status:", sold_status)
        print("Displayed all available plants.")


def update_plant():
    id = int(input("Enter plant ID to update: "))  # Using ID for updating
    cursor.execute("select * from plants where id = {}".format(id))
    if cursor.fetchone() is None:
        print("Plant ID {} not found. Please try again.".format(id))
        return  # Exit the function if the ID does not exist
    stock = int(input("Enter new stock quantity: "))
    price = float(input("Enter new plant price: "))
    sold = int(input("Is the plant sold? (1 for Yes, 0 for No): "))

    query = "update plants set stock = {}, price = {}, sold = {} where id = {}".format(stock, price, sold, id)
    cursor.execute(query)
    db.commit()
    print("Plant updated successfully!")


def search_plant():
    name = input("Enter plant name to search: ")
    query = "select * from plants where name like '%{}%'".format(name)
    cursor.execute(query)
    results = cursor.fetchall()
    if results:
        print("Search Results:")
        for plant_id, name, plant_type, stock, price, sold in results:
            sold_status = "Sold" if sold else "Not Sold"
            print("ID:", plant_id, "Name:", name, "Type:", plant_type, "Stock:", stock, "Price:", price, "Status:", sold_status)
        print("Search completed successfully.")
    else:
        print("No plants found with the name '{}'.".format(name))


def delete_plant():
    id = int(input("Enter plant ID to delete: "))  # Using ID for deletion
    query = "delete from plants where id = {}".format(id)
    cursor.execute(query)
    db.commit()
    print("Plant deleted successfully!")


while True:
    print("\n" + "=" * 40)
    print(" " * 10 + "🌿 PLANT STOCK ORGANIZER 🌿")
    print("=" * 40)
    print("1. Add Plant")
    print("2. View Plants")
    print("3. Update Plant")
    print("4. Search Plant")
    print("5. Delete Plant")
    print("6. Exit")
    print("=" * 40)

    choice = input("Choose an option (1-6): ")

    if choice == '1':
        add_plant()
    elif choice == '2':
        view_plants()
    elif choice == '3':
        update_plant()
    elif choice == '4':
        search_plant()
    elif choice == '5':
        delete_plant()
    elif choice == '6':
        print("Exiting the program")
        break
    else:
        print("Invalid choice. Please try again.")

    # Ask if the user wants to continue
    ch = input("Do you want to continue? (y/n): ")
    if ch == 'n':
        print("Exiting the program")
        break

cursor.close()
db.close()
