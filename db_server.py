import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def insert_tasks(tasks):

    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

    cursor = conn.cursor()

    query = """
    INSERT INTO tasks (notion_id, task_name, status, due_date)
    VALUES (%s, %s, %s, %s)
    ON CONFLICT (notion_id)
    DO UPDATE SET
        task_name = EXCLUDED.task_name,
        status = EXCLUDED.status,
        due_date = EXCLUDED.due_date;
    """

    for task in tasks:
        cursor.execute(query, (
            task["notion_id"],
            task["task_name"],
            task["status"],
            task["due_date"]
        ))

    conn.commit()
    cursor.close()
    conn.close()

    print("✅ Synced to PostgreSQL")