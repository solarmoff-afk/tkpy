# tkpy
Python библиотека с открытым исходным кодом для скачивания текстовых квестов из приложения ТК

# Методы API
Всего в библиотеке представлено 3 метода для работы с api ТК

## init
**Возвращает:** ничего

```py
api.init(user_id = "Сюда UserID. Можно не указывать", version = "Версия. Можно не указывать")
```

## getQuests
**Возвращает:** список

```py
api.getQuests(10) # Сколько квестов вернуть. Если ничего не указывать - метод выдаст все
```

## getQuest 
**Возвращает:** строку

```py
api.getQuest(888) # Любой айди. Его можно получить через api.getQuests
```

# Пример
```py
from tk import TK

api = TK()
api.init()

all_quests = api.getQuests()
print(f"Всего квестов: {len(all_quests)}")

first_10 = api.getQuests(10)
quest_names = [q.get('name') for q in first_10]
print(f"Первые 10: {quest_names}")

if first_10:
    quest_id = first_10[0]['id']
    quest_data = api.getQuest(quest_id)
    
    if quest_data:
        print(f"Получен квест, размер: {len(quest_data)} символов")
        with open(f"quest_{quest_id}.json", "w", encoding="utf-8") as f:
            f.write(quest_data)
    else:
        print("Не удалось получить квест")
```

# Зависимости
- **requests:** для запросов на сервера ТК

# Важно
> НЕ ИСПОЛЬЗУЙТЕ ЭТИ КВЕСТЫ В ЦЕЛЯХ ПУБЛИКАЦИИ НА ДРУГИЕ ПЛОЩАДКИ. Все квесты опубликованы для общего ознакомления в формате ТК и на случай, если с серверами ТК что-то случится (Останется эта дампа). Скрипт получения всех квестов не публикуется ни при каких обстоятельствах.