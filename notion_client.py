import requests
import os
from dotenv import load_dotenv

load_dotenv()

NOTION_TOKEN = os.getenv("NOTION_TOKEN")
DATABASE_ID = os.getenv("DATABASE_ID")

# เตรียมการเชื่อมกับ notion 
headers = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Content-Type": "application/json",
    "Notion-Version": "2022-06-28",
}


def fetch_tasks():
    # เชื่อมกับ Notion 
    response = requests.post(
        f"https://api.notion.com/v1/databases/{DATABASE_ID}/query",
        headers=headers
    )

    data = response.json()
    tasks = []

    for page in data.get("results", []):
        # แบ่งข้อมูล
        properties = page["properties"]

        notion_id = page["id"]

        task_name = (
            properties["Task Name"]["title"][0]["plain_text"]
            if properties["Task Name"]["title"] else None
        )

        status = (
            properties["Status"]["status"]["name"]
            if properties["Status"]["status"] else None
        )

        due_date = (
            properties["Due Date"]["date"]["start"]
            if properties["Due Date"]["date"] else None
        )

        tasks.append({
            "notion_id": notion_id,
            "task_name": task_name,
            "status": status,
            "due_date": due_date
        })

    return tasks