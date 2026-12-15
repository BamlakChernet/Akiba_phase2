
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# Load environment variables
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def connect_to_database():
    connection = None

    try:
        # Connect to PostgreSQL
        connection = psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )

        print("Successfully connected to PostgreSQL!")
        print("Database:", DB_NAME)

        # Read analytical SQL queries
        queries_file = PROJECT_ROOT / "database" / "queries.sql"
        sql_content = queries_file.read_text(encoding="utf-8")

        # Execute each SQL query separately
        queries = [
            query.strip()
            for query in sql_content.split(";")
            if query.strip() and not query.strip().startswith("--")
        ]

        with connection.cursor() as cursor:
            for index, query in enumerate(queries, start=1):
                print(f"\n========== QUERY {index} ==========")

                cursor.execute(query)

                if cursor.description:
                    columns = [column.name for column in cursor.description]
                    rows = cursor.fetchall()

                    print(" | ".join(columns))
                    print("-" * 60)

                    for row in rows:
                        print(" | ".join(str(value) for value in row))

                    print(f"\nTotal rows: {len(rows)}")

        print("\nAll analytical queries executed successfully!")

    except (psycopg.Error, OSError) as error:
        print("Database or file operation failed:", error)

    finally:
        if connection is not None:
            connection.close()
            print("\nDatabase connection closed.")


if __name__ == "__main__":
    connect_to_database()
