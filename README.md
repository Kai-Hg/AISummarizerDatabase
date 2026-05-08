# AI Summarizer

A simple AI-powered application that summarizes text files.

## Features

- Upload `.txt` files
- Preview file content
- Summarize text files using Gemini
- Save and review summary history

---

## Tech Stack

- Python
- SQLite
- Streamlit
- Google Generative AI
- python-dotenv

---

## Project Structure

```text
AISummarizerDatabase/
│
├── database/
│   └── summaries.db
│
├── src/
│   ├── app.py
│   ├── db.py
│   └── gemini.py
│
├── requirements.txt
├── .gitignore
└── README.md
```
--- 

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

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_api_key_here
```