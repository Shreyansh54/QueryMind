import ollama

def explain_sql(sql_query):

    prompt = f"""
Explain this SQL query in simple English:

{sql_query}

Explain in 1-2 sentences only.
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]