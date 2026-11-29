# Module 1: Data Storage & Date Validation
# Author: Lavanya Tyagi (S26CSEU2687)

import csv
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "tasks.csv")
DATE_FORMAT = "%Y-%m-%d"


def parse_deadline(date_str):
    """Convert YYYY-MM-DD string into a date object, or return None if invalid."""
    if not date_str:
        return None
    try:
        return datetime.strptime(str(date_str).strip(), DATE_FORMAT).date()
    except ValueError:
        return None


def load_tasks(filename=FILE_NAME):
    """Load tasks from CSV file into a list of dictionaries."""
    tasks = []
    if not os.path.exists(filename):
        return tasks

    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = (row.get("name") or "").strip()
                deadline = (row.get("deadline") or "").strip()
                status = (row.get("status") or "Pending").strip()
                if name and parse_deadline(deadline) is not None:
                    tasks.append({
                        "name": name,
                        "deadline": deadline,
                        "status": status if status in ("Pending", "Completed") else "Pending"
                    })
    except OSError as err:
        print(f"Warning: Could not read file ({err}). Starting with empty list.")
    return tasks


def save_tasks(tasks, filename=FILE_NAME):
    """Save all tasks to CSV file."""
    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "deadline", "status"])
            writer.writeheader()
            writer.writerows(tasks)
    except OSError as err:
        print(f"Error saving tasks: {err}")
