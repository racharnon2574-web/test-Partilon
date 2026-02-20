from notion_client import fetch_tasks

if __name__ == "__main__":
    tasks = fetch_tasks()

    for task in tasks:
        print("Task Name:", task["task_name"])
        print("Status:", task["status"])
        print("Due Date:", task["due_date"])
        print("-" * 40)