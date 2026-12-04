# AI Sales Enquiry Assistant

An AI-powered sales enquiry management application that helps businesses manage customer enquiries, generate AI-assisted responses, and classify enquiries based on product category and priority.

## Features

- Customer enquiry submission
- SQLite database storage
- AI-generated enquiry summaries
- AI-suggested customer replies
- Automatic category classification
- Priority classification (High, Medium, Low)
- Dashboard with enquiry statistics
- Search and filter customer records
- CSV export
- Error handling for Ollama connection issues

## Technologies Used

- Python 3.11
- Streamlit
- SQLite
- Ollama
- Llama 3.2 1B
- Pandas

## Project Structure

```text
AI-Sales-Enquiry-Agent/
│
├── app.py
├── ai_assistant.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Sales-Enquiry-Agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from https://ollama.com/

### 5. Download the AI model

```bash
ollama pull llama3.2:1b
```

### 6. Start Ollama

```bash
ollama serve
```

Keep Ollama running while using the application.

### 7. Run the Streamlit application

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run app.py
```

The application will open in your browser.

## How It Works

1. A customer submits an enquiry.
2. The application saves the enquiry in SQLite.
3. Ollama's Llama 3.2 model generates a summary and suggested reply.
4. Python logic classifies the enquiry by category and priority.
5. The dashboard displays enquiry statistics.
6. Users can search, filter, and export enquiry records.

## Author

AI Sales Enquiry Assistant – Final Year Project
