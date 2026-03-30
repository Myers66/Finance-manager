from models import Transaction, Category, FinanceManager
from storage import load_data, save_data

def main():
    # Загружаем данные из файла
    transactions, categories = load_data()

    # Создаём менеджер и наполняем его загруженными списками
    manager = FinanceManager()
    manager.transactions = transactions
    manager.categories = categories

    # Основной цикл меню
    while True:
        print("\n=== Менеджер личных финансов ===")
        print("1. Добавить транзакцию")
        print("2. Показать все транзакции")
        print("3. Показать баланс")
        print("4. Показать транзакции по категории")
        print("5. Добавить категорию")
        print("6. Показать все категории")
        print("7. Выйти")
        choice = input("Выберите пункт: ")

        if choice == "1":
            print("\n--- Добавление транзакции ---")
            if not manager.categories:
                print("Сначала создайте хотя бы одну категорию (пункт 5).")
                continue
            print("Доступные категории:")
            for cat in manager.categories:
                print(cat)
            try:
                amount = float(input("Сумма (положительная — доход, отрицательная — расход): "))
                description = input("Описание: ")
                date = input("Дата (ГГГГ-ММ-ДД): ")
                category_id = int(input("ID категории: "))
                # Проверка существования категории
                if not any(cat.id == category_id for cat in manager.categories):
                    print("Категория с таким ID не найдена.")
                    continue
                transaction = Transaction(amount, description, date, category_id)
                manager.add_transaction(transaction)
                print("Транзакция добавлена.")
            except ValueError:
                print("Ошибка: сумма и ID категории должны быть числами.")

        elif choice == "2":
            print("\n--- Все транзакции ---")
            if not manager.transactions:
                print("Транзакций пока нет.")
            else:
                for t in manager.transactions:
                    # Найдём название категории по id
                    cat_name = "Неизвестно"
                    for cat in manager.categories:
                        if cat.id == t.category_id:
                            cat_name = cat.name
                            break
                    print(f"{t.date} | {t.description} | {t.amount} руб. | Категория: {cat_name}")

        elif choice == "3":
            balance = manager.get_balance()
            print(f"\nТекущий баланс: {balance} руб.")

        elif choice == "4":
            print("\n--- Транзакции по категории ---")
            if not manager.categories:
                print("Нет категорий.")
                continue
            print("Доступные категории:")
            for cat in manager.categories:
                print(cat)
            try:
                cat_id = int(input("Введите ID категории: "))
                filtered = manager.get_transactions_by_category(cat_id)
                if not filtered:
                    print("Нет транзакций в этой категории.")
                else:
                    for t in filtered:
                        print(f"{t.date} | {t.description} | {t.amount} руб.")
            except ValueError:
                print("Ошибка: ID категории должно быть целым числом.")

        elif choice == "5":
            print("\n--- Добавление категории ---")
            name = input("Название категории: ").strip()
            if not name:
                print("Название не может быть пустым.")
                continue
            # Определяем следующий id
            if manager.categories:
                new_id = max(cat.id for cat in manager.categories) + 1
            else:
                new_id = 1
            new_category = Category(new_id, name)
            manager.categories.append(new_category)
            print(f"Категория '{name}' добавлена с ID {new_id}.")

        elif choice == "6":
            print("\n--- Все категории ---")
            if not manager.categories:
                print("Категорий пока нет.")
            else:
                for cat in manager.categories:
                    print(cat)

        elif choice == "7":
            save_data(manager.transactions, manager.categories)
            print("Данные сохранены. До свидания!")
            break

        else:
            print("Неверный пункт. Попробуйте снова.")

if __name__ == "__main__":
    main()