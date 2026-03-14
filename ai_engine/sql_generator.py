import ollama

SCHEMA_DESCRIPTION = """
Tables:

employees(id, name, department_id)
departments(id, name)
feedback(id, employee_id, rating)

Relationships:

employees.department_id = departments.id
employees.id = feedback.employee_id
"""

def generate_sql(question: str):

    prompt = f"""
You are a SQL expert.

Database schema:

{SCHEMA_DESCRIPTION}

User question:
{question}

Return only the SQL query.
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    sql_query = response["message"]["content"]

    # clean formatting
    sql_query = sql_query.replace("```sql", "")
    sql_query = sql_query.replace("```", "")
    sql_query = sql_query.replace("\\n", " ")
    sql_query = sql_query.strip()

    return sql_query