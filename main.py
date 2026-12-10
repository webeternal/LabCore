from psycopg2 import Error as PsycopgError

from database import init_db
from ui import menu


def main():
    try:
        init_db()
        menu()
    except PsycopgError as error:
        print(f"Database error: {error}")
        print("Check that PostgreSQL is running and the PG* connection settings are correct.")
    except KeyboardInterrupt:
        print("\nExiting LabCore.")


if __name__ == "__main__":
    main()
