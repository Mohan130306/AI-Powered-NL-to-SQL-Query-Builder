from ollama import chat
from ai.schema_reader import get_schema


def generate_sql(user_question):
    schema = get_schema()

    prompt = f"""
You are an expert SQLite SQL generator.

Database Schema:
{schema}

Rules:
1. Generate ONLY SQLite SELECT queries.
2. Do NOT generate explanations.
3. Do NOT generate markdown.
4. Do NOT generate code blocks.
5. Return only the SQL query.
6. Use only the tables and columns provided in the schema.

Question:
{user_question}
"""

    response = chat(
        model="mistral",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()


if __name__ == "__main__":
    question = input("Ask a question: ")

    sql = generate_sql(question)

    print("\nGenerated SQL:")
    print(sql)