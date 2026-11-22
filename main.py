from interface.menu import Menu
from database.db_connection import get_connection


def main():
    connection = None
    try:
        connection = get_connection()
        connection.close()
        print("Database connection successful.")
        app = Menu()
        app.run()
    except Exception as error:
        print("Unable to start the application.")
        print("Check your database settings and connection.")
        print("Error:", error)
    except KeyboardInterrupt:
        print("\nApplication has been force quit.")
    finally:
        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    main()