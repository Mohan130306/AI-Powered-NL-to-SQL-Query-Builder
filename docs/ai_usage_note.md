# AI Usage Note

## Project Title

AI-Powered Natural Language to SQL Query Builder for SQLite

---

## Objective

The objective of this project is to enable non-technical users to interact with a SQLite database using natural language instead of writing SQL queries manually.

The system uses Artificial Intelligence to understand user questions, generate SQL queries, validate them for safety, execute them on a SQLite database, and present the results in a user-friendly format.

---

## AI Technologies Used

### AI Model

* Ollama
* Mistral (Local Large Language Model)

### Development Assistance

AI coding assistants were used during development for:

* Architecture planning
* Code generation
* Debugging support
* Documentation preparation
* Test case creation

---

## How AI Was Used

### 1. Natural Language to SQL Conversion

The primary AI capability implemented in this project is converting natural language questions into valid SQLite SQL queries.

Example:

User Input:

Show all students with CGPA above 8.5

Generated SQL:

SELECT * FROM students WHERE cgpa > 8.5;

---

### 2. Database Schema Understanding

The application dynamically reads the SQLite database schema and provides it to the AI model as context.

Example Schema:

Table: students

Columns:

* student_id
* name
* department
* cgpa
* year

This allows the AI model to generate context-aware SQL queries.

---

### 3. Agent Workflow

The implemented workflow is:

User Question
↓
Read Database Schema
↓
Generate SQL Using Mistral
↓
Safety Validation
↓
Execute Query
↓
Display Results

This demonstrates an AI-assisted agent workflow.

---

### 4. Safety Validation

To prevent harmful database operations, generated SQL queries are validated before execution.

Allowed:

* SELECT

Blocked:

* INSERT
* UPDATE
* DELETE
* DROP
* ALTER
* TRUNCATE
* ATTACH
* PRAGMA

Example:

User Input:
Delete all students

Generated SQL:
DELETE FROM students;

Result:
Query Blocked by Safety Layer

---

## Prompts Used

Example Prompt:

You are an expert SQLite SQL generator.

Database Schema:
{schema}

Rules:

* Generate only SQLite SELECT queries.
* Return SQL only.
* Do not provide explanations.
* Use only the provided schema.

Question:
{user_question}

---

## Challenges Faced

1. Ensuring the AI generated valid SQLite syntax.
2. Preventing dangerous SQL execution.
3. Handling incorrect or ambiguous user questions.
4. Maintaining reliable database connectivity.

---

## Lessons Learned

* Prompt engineering significantly impacts SQL quality.
* Safety validation is essential when using AI-generated code.
* Combining AI with databases enables powerful user experiences.
* Local LLMs can be used effectively without external API costs.

---

## Conclusion

The project successfully demonstrates how AI can bridge the gap between natural language and database querying. Users can retrieve information from a SQLite database using plain English while ensuring security through query validation mechanisms.
