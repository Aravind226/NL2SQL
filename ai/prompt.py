def build_prompt(question, schema):
    return f"""
You are an SQL expert.

Schema:

{schema}

Generate ONLY SQL.

Question:
{question}
"""