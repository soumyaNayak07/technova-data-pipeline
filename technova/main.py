
import logging
import pandas as pd

from database import engine
from snowflake_connection import get_snowflake_connection
from snowflake.connector.pandas_tools import write_pandas


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    postgres_connection = None
    snowflake_connection = None

    try:
        # --------------------------------
        # 1. EXTRACT DATA FROM POSTGRESQL
        # --------------------------------

        logging.info("Connecting to PostgreSQL...")

        with engine.connect() as postgres_connection:

            logging.info("PostgreSQL connection successful.")

            raw_employees = pd.read_sql(
                "SELECT * FROM employees",
                postgres_connection
            )

            logging.info(
                f"Extracted {len(raw_employees)} employee records."
            )

            raw_departments = pd.read_sql(
                "SELECT * FROM departments",
                postgres_connection
            )

            logging.info(
                f"Extracted {len(raw_departments)} department records."
            )

        # --------------------------------
        # 2. CONNECT TO SNOWFLAKE
        # --------------------------------

        logging.info("Connecting to Snowflake...")

        snowflake_connection = get_snowflake_connection()

        logging.info("Snowflake connection successful.")

        # --------------------------------
        # 3. LOAD EMPLOYEES INTO SNOWFLAKE
        # --------------------------------

        logging.info("Loading employees into Snowflake RAW...")

        employee_result = write_pandas(
            conn=snowflake_connection,
            df=raw_employees,
            table_name="EMPLOYEES",
            database="TECHNOVA_DB",
            schema="RAW",
            auto_create_table=True,
            overwrite=True
        )

        employee_success, employee_chunks, employee_rows, employee_output = employee_result

        if not employee_success:
            raise RuntimeError("Employee data loading failed.")

        logging.info(
            f"Loaded {employee_rows} employee records into Snowflake."
        )

        # --------------------------------
        # 4. LOAD DEPARTMENTS INTO SNOWFLAKE
        # --------------------------------

        logging.info("Loading departments into Snowflake RAW...")

        department_result = write_pandas(
            conn=snowflake_connection,
            df=raw_departments,
            table_name="DEPARTMENTS",
            database="TECHNOVA_DB",
            schema="RAW",
            auto_create_table=True,
            overwrite=True
        )

        department_success, department_chunks, department_rows, department_output = department_result

        if not department_success:
            raise RuntimeError("Department data loading failed.")

        logging.info(
            f"Loaded {department_rows} department records into Snowflake."
        )

        logging.info("PostgreSQL to Snowflake transfer completed successfully.")

    except Exception as e:

        logging.error(f"Pipeline failed: {e}")

    finally:

        if snowflake_connection is not None:
            snowflake_connection.close()
            logging.info("Snowflake connection closed.")


if __name__ == "__main__":
    main()
