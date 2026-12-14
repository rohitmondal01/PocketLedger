"""Optional AI summary using a locally running Ollama server.

The application sends only aggregated totals and transaction descriptions
for the selected period. Do not include sensitive customer information.
"""
import json
import urllib.request
import urllib.error
from src.database import get_all_transactions, get_totals


def create_financial_summary(model="llama3.2", db_path=None):
    totals = get_totals() if db_path is None else get_totals(db_path)
    transactions = get_all_transactions() if db_path is None else get_all_transactions(db_path)

    if not transactions:
        return "There are no transactions yet. Add income and expenses before requesting a summary."

    # Limit the prompt to recent entries and aggregate figures.
    recent = transactions[:30]
    prompt_data = {
        "total_income": totals["income"],
        "total_expenses": totals["expense"],
        "current_balance": totals["balance"],
        "recent_transactions": [
            {"type": item["transaction_type"], "amount": item["amount"],
             "description": item["description"], "date": item["created_at"]}
            for item in recent
        ]
    }
    prompt = (
        "You are a careful financial record assistant. Summarize these shop "
        "records in simple language. Explain income, expenses, balance and "
        "notable spending categories. Do not invent facts or give investment "
        "advice. Mention that the figures depend on the records provided.\n\n"
        + json.dumps(prompt_data, ensure_ascii=False)
    )
    payload = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False
    }).encode("utf-8")
    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result.get("response", "The AI returned an empty response.")

    except urllib.error.HTTPError as e:
        return (
            f"Ollama returned an error ({e.code}). "
            f"Is the model '{model}' downloaded? "
            f"Try running: ollama pull {model}"
        )

    except urllib.error.URLError:
        return (
            "Could not connect to Ollama. Make sure Ollama "
            "is installed and running."
        )

    except (TimeoutError, json.JSONDecodeError):
        return (
            "The AI request timed out or returned an invalid "
            "response. Please try again."
        )
