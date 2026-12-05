"""
Задача 3 (advanced). Обработка логов с уровнями.

Лог — список строк "LEVEL:message".

3.1. Верните dict: {уровень: количество записей}.
3.2. Верните список сообщений уровня "ERROR".
3.3. Верните список уровней, отсортированных по
     убыванию частоты (key=lambda).
3.4. Верните True, если есть и "ERROR", и "WARN".
3.5. Верните список сообщений длиной > 4 в верхнем регистре.
"""
import re

def level_counts(logs):
    pattern = re.compile(r'(\w+):(\w+)')
    new_dic = {}
    for el in logs:
        if re.match(pattern, el).group(1) not in new_dic:
            new_dic[re.match(pattern, el).group(1)] = 1
        else:
            new_dic[re.match(pattern, el).group(1)] += 1
    return new_dic


def error_messages(logs):
    errors = []
    [errors.append(re.match(r'(\w+):(\w+)', el).group(2)) for el in logs if 'ERROR' in el]
    return errors


def levels_by_frequency(logs):
    new_dic = level_counts(logs)
    return sorted(new_dic, key=lambda x: new_dic[x], reverse=True)


def has_error_and_warn(logs):
    a = set([re.match(r'(\w+):(\w+)', el).group(1) for el in logs])
    return "ERROR" in a and "WARN" in a


def long_messages_upper(logs):
    a = [re.match(r'(\w+):(\w+)', el).group(2) for el in logs if len(re.match(r'(\w+):(\w+)', el).group(2)) > 4]
    return [el.upper() for el in a]


if __name__ == "__main__":
    logs = ["INFO:start", "WARN:slow", "ERROR:fail", "INFO:done", "ERROR:crash"]
    assert level_counts(logs) == {"INFO": 2, "WARN": 1, "ERROR": 2}
    assert error_messages(logs) == ["fail", "crash"]
    assert levels_by_frequency(logs) == ["INFO", "ERROR", "WARN"]
    assert has_error_and_warn(logs) is True
    assert long_messages_upper(logs) == ["START", "CRASH"]
    print("task3 (advanced): все тесты пройдены.")
