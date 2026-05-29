import sqlite3

from langchain_groq import ChatGroq
from genai_examples.config import get_groq_api_key

api_key = get_groq_api_key()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    groq_api_key=api_key,
    temperature=0
)

conn = sqlite3.connect("products.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    part_number TEXT,
    name TEXT,
    buyable INTEGER,
    published INTEGER,
    mark_for_delete INTEGER
)
""")

cursor.execute("DELETE FROM products")

cursor.executemany("""
INSERT INTO products 
(part_number, name, buyable, published, mark_for_delete)
VALUES (?, ?, ?, ?, ?)
""", [
    ("LAP123", "Laptop Pro 15", 0, 1, 0),
    ("MOB456", "Mobile X", 1, 1, 0),
    ("MON789", "Monitor HD", 1, 1, 1),
    ("TAB222", "Tablet Mini", 1, 0, 0)
])

conn.commit()

question = input("Ask database question: ")

schema = """
Table: products

Columns:
- id INTEGER
- part_number TEXT
- name TEXT
- buyable INTEGER
- published INTEGER
- mark_for_delete INTEGER
"""

prompt = f"""
You are a SQL generator.

Convert the user question into a SQLite SELECT query.

Rules:
- Return only SQL.
- Use only SELECT.
- Do not use INSERT, UPDATE, DELETE, DROP, ALTER.
- Use the given schema only.

Schema:
{schema}

User question:
{question}
"""

response = llm.invoke(prompt)

sql_query = response.content.strip()

print("\nGenerated SQL:")
print(sql_query)

if not sql_query.lower().startswith("select"):
    raise ValueError("Only SELECT queries are allowed.")

cursor.execute(sql_query)

rows = cursor.fetchall()

print("\nQuery Results:")
for row in rows:
    print(row)

conn.close()
