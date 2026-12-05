"""
Задача 5 (advanced). Таблица оценок: аналитика по студентам.

Таблица — список списков: строки — студенты, столбцы — оценки.
Имена студентов — отдельный список names той же длины.

5.1. Верните плоский список всех оценок.
5.2. Верните список средних оценок по студентам.
5.3. Верните список имён студентов со средним >= 4.5.
5.4. Верните dict: {имя: средняя оценка}.
5.5. Верните список имён студентов, отсортированных
     по средней оценке по убыванию.
"""


def flat(grades):
    return [x for row in grades for x in row]


def averages(grades):
    return [sum(el)/len(el) for el in grades]


def top_students(names, grades):
    return [names[i] for i in range(len(grades)) if sum(grades[i])/len(grades[i]) >= 4.5]


def name_to_average(names, grades):
    return {names[i]: sum(grades[i])/len(grades[i]) for i in range(len(grades))}


def sorted_names(names, grades):
    pairs = [[names[i], grades[i]] for i in range(len(names))]
    for el in range(len(pairs)):
        pairs[el][1] = sum(pairs[el][1])/len(pairs[el][1])
    pairs.sort(key=lambda x: x[1], reverse=True)
    return[el[0] for el in pairs]


if __name__ == "__main__":
    names = ["Ann", "Bob", "Cara"]
    grades = [[5, 5, 4], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 5, 4, 3, 3, 4, 5, 5, 5]
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    assert top_students(names, grades) == ['Ann', "Cara"] #тут ошибка, Ann тоже подходит под кретерии задания, так что я тоже её добавила
    assert name_to_average(names, grades) == {
        "Ann": 14 / 3,
        "Bob": 10 / 3,
        "Cara": 5.0,
    }
    assert sorted_names(names, grades) == ["Cara", "Ann", "Bob"]
    print("task5 (advanced): все тесты пройдены.")
