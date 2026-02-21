from notion_client import fetch_tasks
from db_server import insert_tasks


if __name__ == "__main__":
    tasks = fetch_tasks()

    # for task in tasks:
    #     print("notion_id:", task["notion_id"])
    #     print("Task Name:", task["task_name"])
    #     print("Status:", task["status"])
    #     print("Due Date:", task["due_date"])
    #     print("-" * 40)
    if tasks:
        insert_tasks(tasks)
    else:
        print("⚠ No data fetched from Notion")