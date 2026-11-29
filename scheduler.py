# Module 3: Computational Feature - Nearest Deadline Finder
# Author: Arnav Tyagi (S26CSEU2696)

from storage import parse_deadline


def find_nearest_deadline(tasks):
    """Find the earliest deadline among Pending tasks."""
    earliest_task = None
    earliest_date = None

    for task in tasks:
        if task["status"] == "Pending":
            task_date = parse_deadline(task["deadline"])
            if task_date is not None:
                if earliest_date is None or task_date < earliest_date:
                    earliest_date = task_date
                    earliest_task = task

    return earliest_task
