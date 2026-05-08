# AI Summarizer
A simple application with use of AI to generate the summaru of text and pdf files.

## Feature
 - File upload
 - Content review
 - summarize txt and pdf files with gemini
 - Review history of use

---

## Tech Stack

- Python
- pandas
- SQLite
- SQLAlchemy
- Streamlit
- Googlegerativeai
- Dotenv

## Project stucture

```text
SalesDashboard/
│
│
├── database/
│   └── summaries.db
│
├── src/
│   ├── app.py
│   ├── db.py
│   ├── gemini.py
│__ .env
│
├── requirements.txt
├── .gitignore
└── README.md
```
---

## Installation
## Installation

Clone repository:

```bash
git clone https://github.com/Kai-Hg/AISummarizerDatabase
```

Move into project folder:

```bash
cd AiDocummentSummarizer
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```