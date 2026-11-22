from database.db_connection import get_connection

try:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT DATABASE()")
    print("Connected to:", cursor.fetchone()[0])
    cursor.close()
    connection.close()
except Exception as error:
    print("Connection failed:", error)