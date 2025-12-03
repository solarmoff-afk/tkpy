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