import json
from datetime import date, datetime, timedelta

def load_data(filename):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data(filename, data):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

def mark_habit(data):
    print("\nYour Habits:")
    habits = list(data.keys())
    for i, habit in enumerate(habits, 1):
        print(f"{i}. {habit}")
    try:
        choice = int(input("Select habit number: ")) - 1
        habit = habits[choice]
        today = str(date.today())
        if today not in data[habit]:
            data[habit].append(today)
            print(f"Marked '{habit}' as done for {today}")
        else:
            print(f"'{habit}' already marked for today.")
    except (IndexError, ValueError):
        print("Invalid selection.")

def get_streak(dates_list):
    """Calculate current streak from a list of 'YYYY-MM-DD' dates."""
    dates = sorted(datetime.strptime(d, "%Y-%m-%d").date() for d in dates_list)
    today = date.today()
    streak = 0

    for i in range(len(dates) - 1, -1, -1):
        if dates[i] == today - timedelta(days=streak):
            streak += 1
        else:
            break
    return streak

def display_habits(data):
    print("\nProgress (Last 7 Days):")
    print("{:<15} {:<8} {:<15} {:<10}".format("Habit", "Streak", "🔥Streak Bar", "🏆Longest"), end="")
    for i in range(7):
        day = (date.today() - timedelta(days=6 - i)).day
        print(f"{day:>3}", end="")
    print()

    for habit, dates in data.items():
        streak = get_streak(dates)
        longest = get_longest_streak(dates)
        bar = create_colored_streak_bar(streak)
        print("{:<15} {:<8} {:<15} {:<10}".format(habit, streak, bar, longest), end="")
        for i in range(7):
            d = str(date.today() - timedelta(days=6 - i))
            print(" ✓ " if d in dates else " ✗ ", end="")
        print()


def create_colored_streak_bar(streak, max_length=7):
    """Returns an emoji bar with 🟩 and ⬜ representing the current streak."""
    filled = min(streak, max_length)
    bar = "🟩" * filled + "⬜" * (max_length - filled)
    return bar
def get_longest_streak(dates_list):
    """Calculate the longest streak ever for a habit."""
    if not dates_list:
        return 0

    dates = sorted(datetime.strptime(d, "%Y-%m-%d").date() for d in dates_list)
    longest = 1
    current = 1

    for i in range(1, len(dates)):
        if dates[i] == dates[i - 1] + timedelta(days=1):
            current += 1
            longest = max(longest, current)
        else:
            current = 1

    return longest


