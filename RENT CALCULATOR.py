#SMART RENT & EXPENSE SPLITTER 
import json

# ------------------ RENT SUMMARY FUNCTION ------------------
def print_summary(month, year, roommates, expenses):
    print(f"\n---- Rent & Expense Summary ({month} {year}) ----")

    total_rent = sum(roommates.values())
    total_expenses = sum(expenses.values())
    total_amount = total_rent + total_expenses

    print("\nRent Distribution:")
    for name, rent in roommates.items():
        print(f"{name:<10} : ₹{rent:,}")

    print("\nShared Expenses:")
    for exp, cost in expenses.items():
        print(f"{exp:<15} : ₹{cost:,}")

    print("\n" + "-" * 40)
    print(f"Total Rent     : ₹{total_rent:,}")
    print(f"Total Expenses : ₹{total_expenses:,}")
    print(f"Grand Total    : ₹{total_amount:,}")
    print("-" * 40)

    split_amount = total_amount // len(roommates)

    print("\nEach Person Pays:")
    for name in roommates:
        print(f"{name:<10} : ₹{split_amount:,}")


# ------------------ SAVE DATA FUNCTION ------------------
def save_to_json(month, year, roommates, expenses):
    data = {
        "month": month,
        "year": year,
        "roommates": roommates,
        "expenses": expenses
    }

    filename = f"rent_data_{month}_{year}.json"

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print(f"\n Data saved successfully to '{filename}'")


# ------------------ MAIN FUNCTION ------------------
def main():
    print("🏠 Smart Rent & Expense Splitter")

    # Month & Year
    month = input("\nEnter month: ").strip()
    year = input("Enter year: ").strip()

    # Roommates
    while True:
        try:
            n = int(input("\nEnter number of roommates: "))
            if n <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid number")

    total_rent = int(input("\nEnter total house rent: ₹"))

    rent_per_person = total_rent // n
    roommates = {}

    print("\nEnter roommate names:")
    for i in range(n):
        name = input(f"Roommate {i + 1} name: ").strip()
        roommates[name] = rent_per_person

    # Expenses
    expenses = {}
    print("\nAdd shared expenses (type 'done' to finish):")

    while True:
        expense_name = input("Expense name: ").strip()
        if expense_name.lower() == "done":
            break

        try:
            amount = int(input("Amount: ₹"))
            expenses[expense_name] = amount
        except ValueError:
            print(" Invalid amount, try again")

    # Print summary
    print_summary(month, year, roommates, expenses)

    # Save data
    save_to_json(month, year, roommates, expenses)


# ------------------ RUN PROGRAM ------------------
if __name__ == "__main__":
    main()
