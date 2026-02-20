from openai import OpenAI
import os
from dotenv import load_dotenv

# load env file
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def generate_sql(user_question):
    schema = """
    Table: orders_data
    Columns:
    - order_id
    - customer_name
    - city
    - product
    - amount
    - order_date
    """

    prompt = f"""
You are an expert MySQL engineer.

Convert the user question into a valid MySQL SELECT query.
Use ONLY the schema provided.
Return only SQL query.
Do not use markdown formatting. 
Do not add backticks.

Schema:
{schema}

User question:
{user_question}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    sql_query = response.choices[0].message.content.strip()
    sql_query = sql_query.replace("```sql", "").replace("```", "").strip()

    return sql_query