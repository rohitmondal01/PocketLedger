# PocketLedger

PocketLedger is a beginner-friendly command-line money tracker for a small shop.
It records income and expenses, stores them permanently in SQLite, creates
financial reports, runs automated tests, and can optionally create an AI summary
using a locally running Ollama model.

## Features

1. Add income
2. Add expense
3. View all transactions
4. Check balance
5. Daily report
6. AI financial summary
7. Exit

The code also includes weekly and monthly report functions for later use.

## Requirements

- Python 3.10 or newer
- Ubuntu, Windows, or macOS
- Internet is not needed for normal use
- Ollama is optional and required only for the AI summary

## Run on Ubuntu

Open Terminal and go to the folder where you extracted PocketLedger:

```bash
cd PocketLedger
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.main
```

The SQLite database is created automatically at `data/pocketledger.db`.
Your transactions remain saved after you close the program.

## Run tests

```bash
python -m pytest -v
```

## Enable AI summary with Ollama

Install and start Ollama using its official installation instructions.
Then download a model:

```bash
ollama pull llama3.2
```

Make sure the Ollama service is running, then launch PocketLedger and choose
option 6. The default model is `llama3.2`; the application calls the local
Ollama endpoint at `http://localhost:11434`.

If the model is not available, the rest of PocketLedger continues to work.

## Git and GitHub

From the project root:

```bash
git init
git status
git add .
git commit -m "Build PocketLedger starter project"
git branch -M main
```

Create an empty repository on GitHub, then connect it:

```bash
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Replace the placeholder with your own repository URL. Do not upload your
personal database or private financial records.

## Project structure

```text
PocketLedger/
├── src/
│   ├── main.py
│   ├── database.py
│   ├── transactions.py
│   ├── reports.py
│   └── ai_summary.py
├── tests/
│   └── test_transactions.py
├── data/
├── requirements.txt
├── README.md
└── .gitignore
```

## Important notes

- Amounts are stored in rupees and accept up to two decimal places.
- Keep descriptions general; do not enter passwords, bank details, or customer
  personal information.
- This is an educational bookkeeping project, not audited accounting software.
- Back up `data/pocketledger.db` if you need to preserve your records.
