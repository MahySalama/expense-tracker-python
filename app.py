from db import get_connection

def add_expense():
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")
    date = input("Enter date (YYYY-MM-DD): ")

    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO expenses (category, amount, description, date) VALUES (%s, %s, %s, %s)" 
    cursor.execute(query, (category, amount, description, date)) 
    conn.commit()

    print("Expense added successfully!")

def list_expenses():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, category, amount, description, date FROM expenses")
    rows = cursor.fetchall()

    print("\n--- All Expenses ---")
    for row in rows:
        print(f"ID: {row[0]}, Category: {row[1]}, Amount: {row[2]}, Description: {row[3]}, Date: {row[4]}")

def total_expenses():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    print(f"\nTotal expenses: {total}")

def delete_expense():
    expense_id = int(input("Enter expense ID to delete: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
    conn.commit()

    print("Expense deleted.")

def menu():
    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. List Expenses")
        print("3. Total Expenses")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()
