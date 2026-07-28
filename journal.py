from datetime import datetime
import os

class Journalsystem:
    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        try:
            entry = input("write your thoughts for today: ")
            with open(self.filename, "a") as file:
                file.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}]\n")
                file.write(entry + "\n\n")
            print("Entry added successfully!")
        except Exception as e:
            print("Error:", e)

    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                data = file.read()
                if data.strip():
                    print("\nsaved Journal Entries")
                    print("-"*30)
                    print(data)
                else:
                    print("No journal entries found.")
        except FileNotFoundError:
            print("sorry!! The journal file does not exist. Please add a new entry first.")

    def search_entry(self):
        try:
            keyword = input("Enter a keyword or date to search: ").lower()
            with open(self.filename, "r") as file:
                entries = file.read().split("\n\n")
            found = False
            print("\nMatching journal Entries")
            print("-"*30)
            for entry in entries:
                if keyword in entry.lower():
                    print(entry)
                    print()
                    found = True
            if not found:
                print("sorry! No matching entries found.")
        except FileNotFoundError:
            print("journal file not found. Please create your first journal entry.")

    def delete_entries(self):
        if os.path.exists(self.filename):
            c = input("Are you sure you want to delete all entries? (yes/no): ")
            if c.lower() == "yes":
                os.remove(self.filename)
                print("All journal entries have been deleted.")
            else:
                print("Delete cancelled.")
        else:
            print("No journal entries to delete.")

def main():
    js = Journalsystem()
    while True:
        print("\n===== Personal Journal system =====")
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for Entry")
        print("4. Delete All Entries")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            js.add_entry()
        elif choice == "2":
            js.view_entries()
        elif choice == "3":
            js.search_entry()
        elif choice == "4":
            js.delete_entries()
        elif choice == "5":
            print("Thank you for using Personal Journal system. Have a great day!!")
            break
        else:
            print("Invalid choice! please select a valid option from the menu.")

if __name__ == "__main__":
    main()
