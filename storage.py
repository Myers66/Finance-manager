import json
from models import Transaction, Category

def save_data(transactions, categories, filename="data.json"):
    """Сохраняет транзакции и категории в JSON-файл."""
    data = {
        "transactions": [
            {
                "amount": t.amount,
                "description": t.description,
                "date": t.date,
                "category_id": t.category_id
            }
            for t in transactions
        ],
        "categories": [
            {
                "id": c.id,
                "name": c.name
            }
            for c in categories
        ]
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_data(filename="data.json"):
    """Загружает транзакции и категории из JSON-файла.
    Если файла нет, возвращает пустые списки."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return [], []

    transactions = [
        Transaction(
            amount=item["amount"],
            description=item["description"],
            date=item["date"],
            category_id=item["category_id"]
        )
        for item in data["transactions"]
    ]
    categories = [
        Category(
            id=item["id"],
            name=item["name"]
        )
        for item in data["categories"]
    ]
    return transactions, categories