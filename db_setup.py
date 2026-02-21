import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

try:
    connect_db = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

    cursor = connect_db.cursor()

    create_table_query = """
    CREATE TABLE tasks (
    notion_id TEXT PRIMARY KEY,
    task_name TEXT,
    status TEXT,
    due_date TIMESTAMP
    );
    """

    cursor.execute(create_table_query)
    connect_db.commit()

    print("✅ Table created successfully!")

except Exception as e:
    print("❌ Error:", e)

finally:
    if connect_db:
        cursor.close()
        connect_db.close()