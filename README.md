# SQuint
### Where every question leads to an insight.

**SQuint** is an AI-powered data analysis application that allows users to interact with their datasets using natural language. Instead of manually writing SQL queries, users can ask questions about their data and let an AI agent translate those questions into SQL, execute the queries, and explain the results in plain language.

Upload your dataset, ask questions, explore the generated SQL, and discover insights hidden in your data.

---

## Overview

Working with data often requires writing SQL queries, understanding database schemas, and interpreting query results. This can become challenging when users are unfamiliar with SQL or need to explore an unfamiliar dataset.

SQuint aims to simplify this process through conversational data analysis.

Users can upload their own datasets and interact with them through a natural-language interface. An integrated Large Language Model (LLM) understands the user's question, generates an appropriate SQL query, executes it against the uploaded dataset, and interprets the results.

Rather than returning only an answer, SQuint also exposes the generated SQL query, allowing users to understand how the answer was obtained.

## Core Workflow

```text
             User Uploads Dataset
                      |
                      v
              Dataset Processing
                      |
                      v
              Database Creation
                      |
                      v
             User Asks a Question
               (Natural Language)
                      |
                      v
                LLM Processing
                      |
                      v
                SQL Generation
                      |
                      v
                SQL Execution
                      |
                      v
               Query Results
                      |
                      v
             LLM Result Interpretation
                      |
                      v
                Final Response
             /                \
            v                  v
       Generated SQL     Natural Language
                              Answer
```

## Key Features

### 1. Custom Dataset Upload
- Upload datasets instead of relying on a predefined database.
- Process uploaded files and make their contents available for querying.
- Dynamically create database tables from uploaded datasets.
- Provide the AI agent with the relevant database schema.

### 2. Natural Language Querying
- Ask questions about uploaded datasets using everyday language.
- Translate natural-language questions into SQL queries.
- Avoid manually writing SQL for every analytical task.
- Support contextual follow-up questions.

### 3. AI-Powered SQL Generation
- Generate SQL queries based on user questions and database schemas.
- Use LLM tool calling to connect language-model reasoning with database operations.
- Execute generated queries and retrieve actual database results.
- Display the generated SQL for transparency.

### 4. Natural Language Insights
- Interpret query results using an LLM.
- Present analytical findings in understandable language.
- Summarize results without requiring users to interpret raw SQL output.

### 5. Conversational Context
- Maintain conversation history.
- Support follow-up questions based on previous interactions.
- Preserve relevant context throughout an analytical session.

### 6. Interactive Frontend
- Provide a browser-based interface instead of a terminal-only experience.
- Display generated SQL queries and AI responses separately.
- Present query results in a structured tabular format.
- Make dataset exploration accessible through a conversational interface.

---

## Technology Stack

The following technologies are proposed for the initial implementation.

| Component | Technology | Purpose |
|---|---|---|
| Frontend | React | User interface |
| Language | TypeScript | Type-safe frontend development |
| Styling | Tailwind CSS | UI styling |
| Backend | FastAPI | Backend API and application logic |
| Programming Language | Python | Dataset processing and SQL execution |
| Data Processing | Pandas | Reading and processing uploaded datasets |
| Database | SQLite | Storing and querying uploaded datasets |
| Database Connectivity | Python `sqlite3` | Database operations |
| AI Integration | LLM API | Natural-language understanding and SQL generation |
| AI Interaction | Tool Calling | Connecting LLM responses with database operations |

*The final technology choices may evolve during development.*

---

## Architecture

SQuint follows an AI-powered database interaction workflow.

### 1. Dataset Processing

The user uploads a dataset through the frontend.

The backend processes the uploaded file, extracts its structure, and prepares it for database storage.

### 2. Database Initialization

The processed dataset is stored in an SQLite database.

The application retrieves relevant schema information, including:
- Table names
- Column names
- Data types
- Available tables and their relationships, where applicable

This information provides the LLM with the context required to generate SQL queries.

### 3. Natural Language Understanding

The user's question is passed to the LLM along with the relevant database schema and conversation context.

The LLM determines what information is required and generates an appropriate SQL query.

### 4. Query Execution

The generated SQL query is passed to the database execution layer.

The application executes the query and retrieves the resulting records.

### 5. Result Interpretation

The query results are sent back to the LLM.

The LLM interprets the returned data and generates a natural-language response that directly addresses the user's question.

### 6. Frontend Response

The frontend presents:
- The original user question
- The generated SQL query
- The natural-language answer
- The query execution results

This makes the analytical process transparent and allows users to inspect how the application arrived at its conclusions.

---

## Project Structure

The following is a proposed project structure. It may change as the implementation evolves.

```text
SQuint/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── hooks/
│   │   ├── types/
│   │   └── App.tsx
│   │
│   ├── public/
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── services/
│   │   ├── database/
│   │   ├── agents/
│   │   └── main.py
│   │
│   ├── tests/
│   └── requirements.txt
│
├── uploads/
│
├── .gitignore
└── README.md
```

---

## Getting Started

SQuint is currently under development.

Installation instructions, environment configuration, and execution commands will be added as the application structure and implementation are established.

### Prerequisites

The proposed development environment requires:

- Python
- Node.js and npm
- Git
- An API key for the selected LLM provider

### Environment Variables

The backend will use environment variables to manage API credentials and application configuration.

Example:

```env
LLM_API_KEY=your_api_key
```

**Important:** Never commit API keys, credentials, or other sensitive configuration files to version control.

---

## Security and Data Handling

Since SQuint allows users to upload their own datasets and execute AI-generated SQL queries, data isolation and query safety are important design considerations.

The application will account for:

- Isolating uploaded datasets between users and sessions.
- Validating generated SQL before execution.
- Restricting database operations to the intended read-only analytical workflow.
- Applying upload size and file-type restrictions.
- Implementing query execution timeouts.
- Automatically cleaning up temporary datasets and database files.
- Protecting API credentials and sensitive configuration.

The database execution layer must enforce these restrictions independently of the LLM. AI-generated SQL should never be treated as inherently safe.

---

## Development Roadmap

The project will be developed incrementally.

- [ ] Understand and reproduce the original terminal-based AI Data Analyst.
- [ ] Implement custom dataset upload functionality.
- [ ] Convert uploaded datasets into SQLite tables.
- [ ] Implement dynamic database connections.
- [ ] Retrieve and provide database schema information to the LLM.
- [ ] Integrate natural-language-to-SQL generation.
- [ ] Implement SQL execution through LLM tool calling.
- [ ] Interpret query results using the LLM.
- [ ] Implement conversational context and follow-up questions.
- [ ] Develop the React frontend.
- [ ] Connect the frontend with the FastAPI backend.
- [ ] Display generated SQL queries and natural-language answers.
- [ ] Display query results in an interactive table.
- [ ] Implement data isolation and query safety.
- [ ] Add testing and deployment configurations.

---

## Learning Resources and Inspiration

### Original Video Reference

The initial implementation of SQuint is inspired by the concepts demonstrated in the following video:

**[Watch the original AI Data Analyst implementation on YouTube](https://youtu.be/OVh9Of64zMg)**

The video demonstrates how to build a terminal-based AI Data Analyst using Python, SQLite, and an LLM API.

The implementation explores several important concepts:

- Connecting Python applications to SQLite databases.
- Using LLMs to generate SQL queries.
- Defining tools that allow an LLM to interact with external systems.
- Executing generated SQL queries.
- Passing execution results back to the LLM.
- Building an agent execution loop.
- Maintaining conversation history for contextual follow-up questions.

SQuint uses these concepts as its initial technical foundation, extending the application with user-provided datasets and a browser-based interface.

---

## Project Vision

SQuint is built around a simple idea:

**Data analysis should begin with a question, not necessarily with a SQL query.**

By combining natural-language understanding, SQL generation, database execution, and conversational AI, SQuint aims to make data exploration more accessible while keeping the underlying analytical process transparent.

The objective is not just to provide answers, but also to show users the SQL queries responsible for generating those answers.

---

## License

A license will be added once the project's distribution and usage terms are finalized.

---

**SQuint — Where every question leads to an insight.**