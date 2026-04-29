# Log Classification System

A hybrid log classification system that combines rule-based matching, sentence-transformer embeddings, a trained machine-learning classifier, and an LLM fallback for legacy or ambiguous log messages.

## Overview

This project classifies application logs into meaningful categories using a tiered approach:

- **Regex rules** for predictable log patterns.
- **Sentence Transformer + classifier** for learned classification on complex log text.
- **OpenAI LLM classification** for `LegacyCRM` logs where training examples may be limited.

The project includes a FastAPI service that accepts a CSV file, classifies each row, and returns a CSV with a new `target_label` column.

## Features

- FastAPI endpoint for CSV upload and classification.
- Hybrid classification pipeline for different log sources.
- Pre-trained local classifier stored in `models/log_classifier.joblib`.
- Training notebook and synthetic training dataset.
- Example input CSV in `resources/test.csv`.

## Project Structure

```text
.
├── classify.py                  # Main classification pipeline
├── processor_regex.py           # Regex-based classification rules
├── processor_bert.py            # Sentence-transformer embedding classifier
├── processor_llm.py             # OpenAI LLM-based classifier for legacy logs
├── server.py                    # FastAPI application
├── models/
│   └── log_classifier.joblib    # Trained ML classifier
├── resources/
│   └── test.csv                 # Sample input CSV
├── training/
│   ├── dataset/
│   │   └── synthetic_logs.csv   # Training data
│   └── training.ipynb           # Model training notebook
└── requirements.txt             # Python dependencies
```

## Requirements

- Python 3.10 or newer
- OpenAI API key for LLM-based `LegacyCRM` classification

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/ganeshtadiboina/Log_classification_system.git
   cd Log_classification_system
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create your environment file:

   ```bash
   cp .env.example .env
   ```

5. Add your OpenAI API key to `.env`:

   ```text
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Running the API

Start the FastAPI server:

```bash
uvicorn server:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Health check endpoint:

```text
GET http://127.0.0.1:8000/
```

## API Usage

Upload a CSV file to:

```text
POST /classify/
```

The CSV must include these columns:

- `source`
- `log_message`

Example:

```csv
source,log_message
ModernCRM,IP 192.168.133.114 blocked due to potential attack
LegacyCRM,Case escalation for ticket ID 7324 failed because the assigned support agent is no longer active.
```

The API returns a CSV file with an additional column:

```text
target_label
```

## Run Local Classification

You can also run the classifier directly:

```bash
python classify.py
```

This reads `resources/test.csv` and writes the classified output to `resources/output.csv`.

## Classification Flow

1. Logs from `LegacyCRM` are classified with the OpenAI LLM processor.
2. Other logs are first checked against regex rules.
3. If no regex rule matches, the sentence-transformer classifier predicts the label.
4. Low-confidence ML predictions are returned as `Unclassified`.

## Notes

- Do not commit `.env`, virtual environments, generated cache files, or generated output CSV files.
- The sentence-transformer model may be downloaded automatically the first time the classifier runs.
- Keep `models/log_classifier.joblib` available because the BERT-based processor depends on it.

## License

This project is intended for educational and portfolio use. Add a license file if you plan to publish it for reuse.
