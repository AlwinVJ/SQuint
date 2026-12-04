import sqlite3

DB_FILE = "store.db"

def connect():
    return sqlite3.connect(f"file:{DB_FILE}?mode=ro", uri=True)


def run_query(query):
    """Runs a SELECT query and returns the rows as text"""
    cleaned_query = query.strip().lower()
    if not cleaned_query.startswith("select"):
        return "Error: only SELECT queries are allowed."

    conn = connect()
    try:
        result = conn.execute(query)
        rows = result.fetchmany(50)
    except sqlite3.Error as e:
        conn.close()
        return f"Error: {e}"

    conn.close()

    text = ""
    for row in rows:
        text = text + str(row) + "\n"
    return text



TOOLS = [
    {
            "name": "run_query",
            "description": "Runs a read-only SQLite SELECT query and returns the rows. If the query fails, the error is returned.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "A single SQLite SELECT query"},
                },
                "required": ["query"],
            },
        },
]

    
        