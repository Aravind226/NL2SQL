from tools import *

def get_context():
    tables = list_tables("college.db")

    context = ""

    for table in tables:
        context += f"\nTABLE: {table}\n"

        context += "Sample Rows:\n"

        rows = sample_rows(
            "college.db",
            table
        )

        for row in rows:
            context += f"{row}\n"