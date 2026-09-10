import sqlite3
from schema_extractor import get_schema
from llm import generate_sql, review_query
import re
from test_tools import get_context

def extract_sql(text):
    text = re.sub(r"```(?:sql)?", "", text, flags=re.IGNORECASE).strip()

    match = re.search(
        r"SELECT[\s\S]*",
        text,
        re.IGNORECASE
    )

    if match:
        sql = match.group(0)
        return sql.rstrip().rstrip(";")

    raise ValueError("No SQL found")

MAX_RETRIES = 5

schema = get_schema("college.db")
context = get_context()

question = input("Ask a question: ")

prompt = f"""
You are a SQLite expert.

Database Schema:
{schema}

Context:
{context}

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
error = 1



conn = sqlite3.connect("college.db")

cursor = conn.cursor()
attempts = 0

while attempts < MAX_RETRIES:
    sql_query = generate_sql(prompt=prompt)
    sql_query = extract_sql(sql_query)

    if not sql_query.strip().upper().startswith("SELECT"):
        raise Exception(
        "Only SELECT queries are allowed"
    )
    print(f"Attempts: {attempts}")
    print("\nGenerated SQL:")
    print(sql_query)
    print("----------------")
    review_prompt = f"""
        Question:
        {question}

        SQL:
        {sql_query}

        Schema:
        {schema}

        Check whether this SQL fully answers the question.

        If correct, return the same SQL.
        If incorrect, return corrected SQL.

        Return ONLY SQL.
        """
    sql_query = review_query(review_prompt)
    sql_query = extract_sql(sql_query)
    try:
        cursor.execute(sql_query)
        break;
    except Exception as e:
        print("SQL Error occured. Retrying...")
        print(e)
        prompt = f"""
        Database Schema:
        {schema}

        Question:
        {question}

        Broken SQL:
        {sql_query}

        SQLite Error:
        {e}

        Fix the SQL.

        Return ONLY SQL.
        """
        attempts+=1


rows = cursor.fetchall()

print("\nResults:")

for row in rows:
    print(row)

conn.close()