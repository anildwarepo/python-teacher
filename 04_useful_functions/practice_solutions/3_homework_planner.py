"""Module 4 practice 3: Homework planner"""

from datetime import date, timedelta


def main():
    today = date.today()
    tasks = [
        {"subject": "Science", "due": today + timedelta(days=5), "minutes": 60},
        {"subject": "History", "due": today - timedelta(days=2), "minutes": 45},
        {"subject": "Maths", "due": today + timedelta(days=1), "minutes": 30},
        {"subject": "Art", "due": today + timedelta(days=9), "minutes": 90},
        {"subject": "English", "due": today, "minutes": 20},
    ]

    for task in sorted(tasks, key=lambda task: task["due"]):
        days_left = (task["due"] - today).days
        if days_left < 0:
            print(f"LATE   {task['subject']:9} was due {abs(days_left)} days ago")
            continue
        label = "SOON" if days_left <= 1 else ""
        print(f"{label:6} {task['subject']:9} {days_left} days left, {task['minutes']} min")

    needed = sum(task["minutes"] for task in tasks if task["due"] >= today)
    print("Time needed:", needed, "minutes")


if __name__ == "__main__":
    main()
