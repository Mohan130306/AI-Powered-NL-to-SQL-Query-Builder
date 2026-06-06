# System Architecture

## Overview

The AI-Powered Natural Language to SQL Query Builder enables users to interact with a SQLite database using plain English.

The system uses the Mistral Large Language Model through Ollama to convert user questions into SQL queries, validates them for safety, executes them on a SQLite database, and displays the results.

---

## Architecture Flow

User Question
↓
Streamlit User Interface
↓
Schema Reader
↓
Mistral AI Model
↓
SQL Generator
↓
Safety Checker
↓
SQLite Database
↓
Query Executor
↓
Results Display
↓
Query Explanation

---

## Components

### Streamlit UI

* Accepts user questions.
* Displays SQL queries.
* Shows results and explanations.

### Schema Reader

* Reads database tables and columns.
* Provides schema context to the AI model.

### SQL Generator

* Uses Mistral to generate SQLite queries.
* Converts natural language into SQL.

### Safety Checker

* Prevents dangerous SQL operations.
* Allows only SELECT statements.

### Query Executor

* Executes validated SQL queries.
* Returns results as DataFrames.

### SQLite Database

* Stores student information.
* Serves as the project's data source.

---

## Security Layer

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

---

## Technology Stack

* Python 3.11
* Streamlit
* SQLite
* Ollama
* Mistral
* Pandas

---

## Agent Workflow

Question
↓
Read Schema
↓
Generate SQL
↓
Validate SQL
↓
Execute Query
↓
Display Results

This workflow demonstrates AI-assisted database interaction.
