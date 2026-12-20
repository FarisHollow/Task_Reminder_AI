
import json

def add_task(title):
    with open("data.json", "r") as file:
        data = json.load(file)

    data["tasks"].append(title)

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    return "Task saved successfully!"


def list_tasks():
    with open("data.json", "r") as file:
        data = json.load(file)

    return data["tasks"]


def add_reminder(title, time):
    with open("data.json", "r") as file:
        data = json.load(file)

    data["reminders"].append({
        "title": title,
        "time": time
    })

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    return "Reminder saved successfully!"


def list_reminders():
    with open("data.json", "r") as file:
        data = json.load(file)

    return data["reminders"]
