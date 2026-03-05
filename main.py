import json
from datetime import date
from utils import load_data, save_data, display_habits, mark_habit

DATA_FILE = "habits.json"

def main():
    data = load_data(DATA_FILE)

    while True:
        print("\n--- Habit Tracker ---")
        print("1. Add Habit")
        print("2. Mark Habit as Done")
        print("3. View Progress")
        print("4. Exit")

        choice = input("Choose an option: ").strip()  # ✅ FIXED: added this line

        if choice == '1':
            habit = input("Enter new habit: ").strip()
            if habit not in data:
                data[habit] = []
                print(f"'{habit}' added.")
            else:
                print("Habit already exists.")
        
        elif choice == '2':
            mark_habit(data)

        elif choice == '3':
            display_habits(data)

        elif choice == '4':
            print("Exiting Habit Tracker. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

        save_data(DATA_FILE, data)

if __name__ == "__main__":
    main()
