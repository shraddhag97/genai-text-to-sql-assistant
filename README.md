## GenAI Text → SQL Assistant

A GenAI-powered application that converts natural language questions into SQL queries and executes them on a real MySQL database.

Built to demonstrate real-world LLM integration with databases using safe query execution and a clean Streamlit interface.

---

## What this project does

Users can type questions like:

* “Top 5 customers by total spending”
* “Total revenue by city”
* “Most sold product”

The system:

1. Converts natural language → SQL using an LLM
2. Validates query for safety
3. Executes query on MySQL database
4. Displays structured results in UI

---

## 🖥️ Demo Screenshot

![App Screenshot](image.png)
---

## Architecture Flow

User Question
→ Prompt Engineering with schema grounding
→ LLM generates SQL
→ Safety validation (SELECT-only queries)
→ MySQL execution
→ Results displayed via Streamlit

---

## Tech Stack

* Python
* OpenAI / LLM API
* MySQL
* Streamlit
* Pandas
* python-dotenv

---

## Project Structure

```
genai-text-to-sql-assistant/
│
├── main.py              # Streamlit UI + execution logic
├── db.py                # MySQL connection
├── llm.py               # LLM prompt + SQL generation
├── .env                 # API keys (not pushed)
├── requirements.txt
└── screenshot.png
```

---

## Setup Instructions

### 1. Clone repo

```
git clone <your_repo_url>
cd genai-text-to-sql-assistant
```

### 2. Create virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Add OpenAI key in `.env`

Create `.env` file:

```
OPENAI_API_KEY=your_key_here
```

### 5. Run app

```
streamlit run main.py
```

---

## Safety Features

* Only SELECT queries allowed
* Blocks DELETE, DROP, UPDATE, INSERT
* Schema grounding prevents hallucinated columns
* Controlled temperature for deterministic SQL

---

## Why this project matters

This project demonstrates real applied GenAI engineering:

* LLM → structured SQL generation
* Prompt engineering with schema grounding
* Safe execution layer
* Database integration
* Streamlit production-style UI




