import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """Create and return a connection to the Aiven MySQL database."""
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    database = os.getenv("DB_NAME")
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    ssl_ca = os.getenv("DB_SSL_CA")

    required_settings = {
        "DB_HOST": host,
        "DB_PORT": port,
        "DB_NAME": database,
        "DB_USER": user,
       "DB_PASSWORD": password,
    }
    missing = [name for name, value in required_settings.items() if not value]
    if missing:
        raise RuntimeError("Missing database settings: " + ", ".join(missing))

    config = {
        "host": host,
        "port": int(port),
        "database": database,
        "user": user,
        "password": password,
    }
    if ssl_ca:
        config["ssl_ca"] = ssl_ca
        config["ssl_verify_cert"] = True

    return mysql.connector.connect(**config)
