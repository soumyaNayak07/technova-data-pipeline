
import os
import snowflake.connector
from dotenv import load_dotenv
from pathlib import Path

# Load credentials from the .env file
load_dotenv(Path(__file__).parent / ".env")


def get_snowflake_connection():

    connection = snowflake.connector.connect(
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        warehouse="TECHNOVA_WH",
        database="TECHNOVA_DB",
        schema="RAW",
        role="ACCOUNTADMIN"
    )

    return connection


# Test connection
if __name__ == "__main__":
    try:
        connection = get_snowflake_connection()

        print("Snowflake connection successful!")

        connection.close()

    except Exception as e:
        print("Connection failed:", e)
