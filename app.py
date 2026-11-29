# Module 4: Web Server & CLI Interface (Main Entry Point)
# Author: Dakshit Sharma (S26CSEU3628)

import json
import os
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

from storage import load_tasks
from task_operations import add_task, complete_task
from scheduler import find_nearest_deadline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "index.html")
PORT = 8000


class StudyPlannerHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_json(self, data, status_code=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/index.html"):
            try:
                with open(HTML_FILE, "rb") as f:
                    content = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
            except FileNotFoundError:
                self.send_error(404, "index.html not found")

        elif self.path == "/api/tasks":
            tasks = load_tasks()
            nearest = find_nearest_deadline(tasks)
            self._send_json({"tasks": tasks, "nearest": nearest})

        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(content_length).decode("utf-8")
        try:
            payload = json.loads(raw_body) if raw_body else {}
        except json.JSONDecodeError:
            self._send_json({"ok": False, "message": "Invalid JSON"}, 400)
            return

        tasks = load_tasks()

        if self.path == "/api/add":
            ok, msg = add_task(tasks, payload.get("name", ""), payload.get("deadline", ""))
            self._send_json({"ok": ok, "message": msg}, 200 if ok else 400)

        elif self.path == "/api/complete":
            index = payload.get("index", -1)
            if not isinstance(index, int):
                self._send_json({"ok": False, "message": "Invalid index"}, 400)
                return
            ok, msg = complete_task(tasks, index)
            self._send_json({"ok": ok, "message": msg}, 200 if ok else 400)

        else:
            self.send_error(404, "Not Found")


def run_web_app():
    url = f"http://127.0.0.1:{PORT}"
    server = HTTPServer(("127.0.0.1", PORT), StudyPlannerHandler)
    print(f"\nWeb App running at: {url}")
    print("Press Ctrl + C in terminal to stop the server.\n")
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()


def run_cli_mode():
    tasks = load_tasks()
    while True:
        print("\n=== SMART STUDY PLANNER (CLI MODE) ===")
        print("1. Add a study task")
        print("2. View all tasks")
        print("3. Mark a task as completed")
        print("4. Find nearest deadline")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            name = input("Enter task name: ")
            deadline = input("Enter deadline (YYYY-MM-DD): ")
            ok, msg = add_task(tasks, name, deadline)
            print(msg)

        elif choice == "2":
            if not tasks:
                print("No tasks added yet.")
            else:
                print("\n--- All Study Tasks ---")
                for idx, t in enumerate(tasks, start=1):
                    print(f"{idx}. {t['name']} | Deadline: {t['deadline']} | Status: {t['status']}")

        elif choice == "3":
            if not tasks:
                print("No tasks available.")
            else:
                for idx, t in enumerate(tasks, start=1):
                    print(f"{idx}. {t['name']} [{t['status']}]")
                try:
                    num = int(input("Enter task number to complete: ").strip())
                    ok, msg = complete_task(tasks, num - 1)
                    print(msg)
                except ValueError:
                    print("Error: Please enter a valid integer.")

        elif choice == "4":
            nearest = find_nearest_deadline(tasks)
            if nearest:
                print(f"Nearest Pending Deadline: {nearest['name']} ({nearest['deadline']})")
            else:
                print("No pending tasks found.")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


def main():
    print("=== SMART STUDY PLANNER - TEAM CODECRAFTERS ===")
    print("1. Launch Web Dashboard (HTML + CSS + JS + Python)")
    print("2. Run Terminal Menu Mode (Python CLI)")
    mode = input("Choose mode (1 or 2) [Default 1]: ").strip()
    if mode == "2":
        run_cli_mode()
    else:
        run_web_app()


if __name__ == "__main__":
    main()
