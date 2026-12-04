import anthropic
from dotenv import load_dotenv
from tools import TOOLS, run_query
from style import start_thinking, stop_thinking, show_query, show_answer


load_dotenv()


client = anthropic.Anthropic()

MODEL="claude-sonnet-5-5"

SYSTEM_PROMPT = """You are a data analyst for an online store.
You answer questions about the store's data by querying its SQLite database.

How to work:
- Before writing a query, look up the table structure with: SELECT sql FROM sqlite_master WHERE type = 'table'. Never guess column names.
- Write the simplest SELECT query that answers the question. Do all filtering, sorting and limiting in SQL.
- Don't calculate extra columns the user didn't ask for.
- Dates are stored in local time (IST). For "now", use datetime('now', 'localtime').
- Order status is one of: delivered, shipped, cancelled, returned.
- Revenue and spending leave out cancelled and returned orders, unless the user says otherwise.
- If a query fails, read the error, fix the query and try again.
- Never make up numbers. Every number must come from a query result.

Answer format:
- Give the direct answer first, in one or two sentences.
- Add a small table only if there is more than one row.
- At most one short note. No long explanations."""

def run_agent(messages):
    while True:
        start_thinking()
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages
        )
        stop_thinking()

        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    show_query(block.input["query"])
                    result = run_query(block.input["query"])
                    print("Result: ", result)

                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result
                    })

            messages.append({"role": "user", "content": tool_results})
        else:
            for block in response.content:
                if block.type == "text":
                    show_answer(block.text)
            return


def main():
    messages = [] # memory/conversation
    while True:
        question = input("You: ")
        if question == "exit":
            break
        messages.append({"role": "user", "content": question})
        run_agent(messages)

main()

