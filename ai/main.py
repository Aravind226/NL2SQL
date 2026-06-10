import sqlite3
from schema_extractor import get_schema
from llm import generate_sql


schema = get_schema("college.db")

question = input("Ask a question: ")

prompt = f"""
You are a SQLite expert.

Database Schema:
{schema}

Rules:
1. Return ONLY SQL.
2. No explanations.
3. No markdown.
4. No comments.
5. No English text.
6. Output must start with SELECT.

Question:
{question}
"""

sql_query = generate_sql(prompt=prompt)

if not sql_query.strip().upper().startswith("SELECT"):
    raise Exception(
        "Only SELECT queries are allowed"
    )

conn = sqlite3.connect("college.db")

cursor = conn.cursor()

print("\nGenerated SQL:")
print(sql_query)
print("----------------")

try:
    cursor.execute(sql_query)

except Exception as e:
    print("SQL Error occured. Retrying....")
    error_prompt = f"""
        Database Schema:
        {schema}

        Question:
        {question}

        Generated SQL:
        {sql_query}

        Database Error:
        {e}

        The SQL is invalid.

        Generate a corrected SQL query.

        Return ONLY SQL.
        """
    sql_query = generate_sql(error_prompt)
    print("\nCORRECTED SQL:")
    print(sql_query)
    cursor.execute(sql_query)

rows = cursor.fetchall()

print("\nResults:")

for row in rows:
    print(row)

conn.close()