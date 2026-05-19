def get_competition_data(spisok):
    # Шаг 1: собираем сумму баллов для каждой команды
    scores = {}

    for race in spisok:
        for team, score in race.items():
            if team not in scores:
                scores[team] = 0
            scores[team] += score

    # Выводим список команд-участниц
    spisok_2 = []
    spisok_2.extend(spisok[0].keys())
    spisok_2.sort()
    print("Команды, участвовавшие в гонке: ", end="")
    for i in range(len(spisok_2)):
        if i != len(spisok_2) - 1:
            print(spisok_2[i], end=", ")
        else:
            print(spisok_2[i])

    # Шаг 2: ищем победителя
    winner_team = None
    winner_score = 0

    for team, score in scores.items():
        if score > winner_score:
            winner_score = score
            winner_team = team

    # Выводим информацию о победителе
    print(f"В гонке победила команда {winner_team} с результатом {winner_score} баллов")


races_data = [
    {'Ferrari': 20, 'Mercedes': 5, 'Aston Martin': 10, 'Williams': 15},
    {'Mercedes': 15, 'Aston Martin': 20, 'Ferrari': 10, 'Williams': 0},
    {'Ferrari': 20, 'Williams': 15, 'Aston Martin': 10, 'Mercedes': 5}
]

get_competition_data(races_data)