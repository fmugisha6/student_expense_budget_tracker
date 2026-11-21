"re the""Create the project tables in the configured MySQL database."""

from pathlib import Path

if __package__:
    from .db_connection import get_connection
else:
    # Support running this file directly with `python database/setup_database.py`.
    from db_connection import get_connection


def setup_database():
    """Apply the SQL statements in schema.sql to the configured database."""
    schema_path = Path(__file__).with_name("schema.sql")
    schema_sql = schema_path.read_text(encoding="utf-8")
    statements = [statement.strip() for statement in schema_sql.split(";") if statement.strip()]

    if not statements:
        raise RuntimeError(f"No SQL statements found in {schema_path}.")

    connection = None
    cursor = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        for statement in statements:
            cursor.execute(statement)

        connection.commit()
        print(f"Database setup complete. Applied {len(statements)} schema statements.")
    except Exception:
        if connection is not None and connection.is_connected():
            connection.rollback()
        raise
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


if __name__ == "__main__":
    setup_database()
