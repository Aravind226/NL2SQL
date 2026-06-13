# NL2SQL Agentic Query System

## Overview

This project is an Agentic Natural Language to SQL (NL2SQL) system built using Python, SQLite, and Large Language Models (LLMs).

The system allows users to ask questions in natural language and automatically generates SQL queries, executes them against a database, and returns results.

Unlike a basic NL2SQL system, this project includes self-correction capabilities that allow the model to repair invalid SQL queries using database error feedback.

---

## Features

### Natural Language to SQL

Convert questions such as:

> Which students are enrolled in DBMS?

into executable SQL queries.

---

### Automatic Schema Extraction

The system dynamically extracts database schema information directly from the SQLite database.

Example:

```text
Students(
    id INTEGER,
    name TEXT,
    cgpa REAL,
    department TEXT
)

Courses(
    id INTEGER,
    course_name TEXT,
    credits INTEGER
)

Enrollments(
    student_id INTEGER,
    course_id INTEGER
)
```

The extracted schema is automatically provided to the language model as context.

---

### Multi-Table Query Support

Supports SQL generation involving:

* JOIN operations
* Aggregations
* Nested queries
* Filtering
* Grouping

Example:

```text
Which students are enrolled in DBMS?
```

---

### SQL Error Correction Agent

If generated SQL fails during execution:

1. SQLite returns an error.
2. The error is provided back to the LLM.
3. The LLM generates a corrected SQL query.
4. The corrected query is executed automatically.

Example:

Broken SQL:

```sql
SELECT *
FROM Students
WHERE student_id = 1;
```

SQLite Error:

```text
no such column: student_id
```

Corrected SQL:

```sql
SELECT *
FROM Students
WHERE id = 1;
```

---

### LLM Abstraction Layer

The project supports multiple LLM providers through a unified interface.

Current providers:

* Gemini API
* Ollama

Switching providers requires no changes to application logic.

Example:

```env
LLM_PROVIDER=gemini
```

or

```env
LLM_PROVIDER=ollama
```

---

## Project Structure

```text
NL2SQL/

├── main.py
├── llm.py
├── schema_extractor.py
├── tools.py
├── setup_db.py
├── college.db
├── .env
└── README.md
```

---

## Components

### main.py

Main application workflow.

Responsibilities:

* Accept user questions
* Generate SQL
* Execute SQL
* Trigger correction loop when necessary
* Display results

---

### llm.py

Language model abstraction layer.

Responsibilities:

* Gemini integration
* Ollama integration
* Model switching

---

### schema_extractor.py

Extracts database schema information.

Responsibilities:

* Discover tables
* Discover columns
* Build schema context

---

### tools.py

Database utility tools.

Responsibilities:

* List tables
* Describe tables
* Sample rows

These tools are intended to support future agent-based database exploration.

---

### setup_db.py

Creates and populates the demo database.

Tables:

* Students
* Courses
* Enrollments

---

## Database Schema

### Students

| Column     | Type    |
| ---------- | ------- |
| id         | INTEGER |
| name       | TEXT    |
| cgpa       | REAL    |
| department | TEXT    |

---

### Courses

| Column      | Type    |
| ----------- | ------- |
| id          | INTEGER |
| course_name | TEXT    |
| credits     | INTEGER |

---

### Enrollments

| Column     | Type    |
| ---------- | ------- |
| student_id | INTEGER |
| course_id  | INTEGER |

Relationships:

```text
Enrollments.student_id -> Students.id

Enrollments.course_id -> Courses.id
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd NL2SQL
```

---

### Create Virtual Environment

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install google-genai
pip install ollama
pip install python-dotenv
```

---

## Ollama Setup

Install Ollama:

https://ollama.com

Pull a model:

```bash
ollama pull llama3:latest
```

Verify installation:

```bash
ollama list
```

---

## Gemini Setup

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here

LLM_PROVIDER=gemini
```

---

## Running the Project

Create the database:

```bash
python3 setup_db.py
```

Start the application:

```bash
python3 main.py
```

Example:

```text
Ask a question:
Which students are enrolled in DBMS?
```

---

## Example Queries

```text
Show all students.
```

```text
Which courses is Alice enrolled in?
```

```text
Count students in each department.
```

```text
Show each student, the courses they take, and the total credits they have earned.
```

```text
Find students enrolled in both DBMS and Machine Learning.
```

---

## Future Improvements

### Planner Agent

Break complex questions into explicit requirements before SQL generation.

---

### Reviewer Agent

Validate whether generated SQL fully satisfies user intent before execution.

---

### Database Exploration Agent

Allow the model to:

* List tables
* Inspect schemas
* Sample rows

before generating SQL.

---

### SQL Repair Dataset Generation

Automatically collect:

```text
Broken SQL
SQLite Error
Corrected SQL
```

triplets for future model fine-tuning.

---

### LoRA Fine-Tuning

Future work includes training a specialized SQL repair model using:

* LoRA
* PEFT
* Unsloth

on collected SQL repair examples.

---

## Technologies Used

* Python
* SQLite
* Ollama
* Gemini API
* Regular Expressions
* Agentic LLM Workflows

---

## Current Workflow

```text
User Question
      ↓
Schema Extraction
      ↓
SQL Generation
      ↓
SQL Execution
      ↓
SQLite Error?
      ↓
Correction Agent
      ↓
Retry
      ↓
Results
```
