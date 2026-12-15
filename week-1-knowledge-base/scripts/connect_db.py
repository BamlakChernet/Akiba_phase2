
import os
import psycopg
from dotenv import load_dotenv

# Load database settings from the .env file
load_dotenv()

# Read database configuration
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def connect_to_database():
    connection = None

    try:
        # Connect Python to PostgreSQL
        connection = psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )

        print("Successfully connected to PostgreSQL!")

        # Execute a test SQL query
        with connection.cursor() as cursor:
            cursor.execute("SELECT current_database(), current_user;")
            result = cursor.fetchone()

            print("Database:", result[0])
            print("User:", result[1])

    except psycopg.Error as error:
        print("Database connection failed:", error)

    finally:
        if connection is not None:
            connection.close()
            print("Database connection closed.")


if __name__ == "__main__":
    connect_to_database()
