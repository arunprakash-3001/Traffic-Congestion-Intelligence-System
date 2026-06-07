from __future__ import annotations

import os
from pathlib import Path

import pymysql

from tcis.config import PROJECT_ROOT


def init_mysql_database() -> None:
    """Create the MySQL database and run sql/schema.sql without the mysql CLI."""
    host = os.getenv("MYSQL_HOST", "localhost")
    port = int(os.getenv("MYSQL_PORT", "3306"))
    user = os.getenv("MYSQL_USER", "root")
    password = os.getenv("MYSQL_PASSWORD", "1234")
    database = os.getenv("MYSQL_DATABASE", "traffic_intelligence")
    schema_path = Path(os.getenv("MYSQL_SCHEMA_PATH", PROJECT_ROOT / "sql" / "schema.sql"))

    connection = pymysql.connect(host=host, port=port, user=user, password=password, autocommit=True)
    try:
        with connection.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{database}`")
            cursor.execute(f"USE `{database}`")

            schema_sql = schema_path.read_text(encoding="utf-8")
            for statement in schema_sql.split(";"):
                statement = statement.strip()
                if statement:
                    cursor.execute(statement)
    finally:
        connection.close()

    print(f"MySQL database initialized: {database}")


if __name__ == "__main__":
    init_mysql_database()

