import sqlite3

def get_schema(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table';"
    )

    tables = cursor.fetchall()

    schema_text = ""

    for table in tables:
        table_name = table[0]

        cursor.execute(
            f"PRAGMA table_info({table_name});"
        )

        columns = cursor.fetchall()

        schema_text += f"\n{table_name}(\n"

        for col in columns:
            column_name = col[1]
            column_type = col[2]

            schema_text += f"    {column_name} {column_type},\n"

        schema_text += ")\n"

    conn.close()

    return schema_text