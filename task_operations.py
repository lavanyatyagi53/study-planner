# Module 2: Core Task Operations (Add & Complete Tasks)
# Author: Vidhi Khandelwal (S26CSEU3642)

from storage import parse_deadline, save_tasks


def add_task(tasks, name, deadline, status="Pending"):
    """Validate and add a new task dictionary to the tasks list."""
    clean_name = str(name or "").strip()
    clean_deadline = str(deadline or "").strip()

    if not clean_name:
        return False, "Task name cannot be empty."

    if parse_deadline(clean_deadline) is None:
        return False, "Invalid date. Use YYYY-MM-DD format (e.g., 2026-12-05)."

    task = {
        "name": clean_name,
        "deadline": clean_deadline,
        "status": status
    }
    tasks.append(task)
    save_tasks(tasks)
    return True, f"Task '{clean_name}' added with deadline {clean_deadline}."


def complete_task(tasks, task_index):
    """Mark task at 0-based task_index as Completed."""
    if task_index < 0 or task_index >= len(tasks):
        return False, "Invalid task number."

    tasks[task_index]["status"] = "Completed"
    save_tasks(tasks)
    return True, f"Task '{tasks[task_index]['name']}' marked as Completed!"
