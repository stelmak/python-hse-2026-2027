# p8_task5.py — Домашняя работа 8, продвинутый уровень.
# Задача 5. Скользящее окно по логу сессий с кортежами.
#
# Сессии — список кортежей (user, start, end), start/end — int.
# Гарантируется, что start <= end, но интервалы могут пересекаться.
#
# Подзадачи:
#   10.1. Вернуть кортеж (min_start, max_end) — общий диапазон времени.
#   10.2. Вернуть список кортежей (user, start, end) в порядке start,
#         при равенстве — по user (сортировка стабильна).
#   10.3. Вернуть максимальное число одновременно активных сессий
#         (через события +1/-1 и while по отсортированным событиям).
#   10.4. Вернуть множество пользователей, у которых был хотя бы
#         один интервал, полностью содержащийся в другом
#         (через двойной while).
#   10.5. Вернуть словарь {user: суммарное время, покрытое
#         объединением его сессий} (учёт пересечений, через while).


def time_span(sessions: list[tuple[str, int, int]]) -> tuple[int | None, int | None]:
    """Общий диапазон времени."""
    if len(sessions) == 0:
        return (None, None)

    min_zn = min(sessions, key=lambda x: x[1])
    max_zn = max(sessions, key=lambda x: x[2])

    return (min_zn[1], max_zn[2])


def sorted_sessions(sessions: list[tuple[str, int, int]]) -> list[tuple[str, int, int]]:
    """Сортировка по (start, user)."""
    sessions.sort(key=lambda x: (x[1], x[0]))
    return sessions


def max_concurrent(sessions: list[tuple[str, int, int]]) -> int:
    """Максимальное число одновременно активных сессий."""
    sessions_out = sorted(sessions, key=lambda x: x[2])
    sessions_in = sorted_sessions(sessions)

    max_ses = 0
    ses_in = 0
    i = 0
    j = 0

    while i < len(sessions_in) and j < len(sessions_out):
        if sessions_in[i][1] < sessions_out[j][2]:
            ses_in += 1
            i += 1
            if ses_in > max_ses:
                    max_ses = ses_in
        else:
            ses_in -= 1
            j += 1

    return max_ses        


def contained_users(sessions: list[tuple[str, int, int]]) -> set[str]:
    """Пользователи с интервалом, вложенным в другой интервал."""
    sessions_out = sorted(sessions, key=lambda x: x[2])
    sessions_in = sorted_sessions(sessions)

    ses_in = 0
    i = 0
    j = 0

    names = set()

    while i < len(sessions_in) and j < len(sessions_out):
        if sessions_in[i][1] < sessions_out[j][2]:
            ses_in += 1
            if ses_in > 2:
                names.add(sessions_in[i][0])
            i += 1
        else:
            ses_in -= 1
            j += 1

    return names   


def merged_duration_by_user(sessions: list[tuple[str, int, int]]) -> dict[str, int]:
    """{user: длина объединения его интервалов}."""

    d = {}
    for name, start, end in sessions:
        if name not in d:
            d[name] = [(start, end)]
        else:
            d[name].append((start, end))

    done = {}
    for k in d:
        new = sorted(d[k])
        now_start = new[0][0]
        now_end = new[0][1]
        dur = 0

        i = 1
        while i < len(new):
            next_start, next_end = new[i]
            if next_start <= now_end:
                now_end = max(now_end, next_end)
            else:
                dur += now_end - now_start
                now_start = next_start
                now_end = next_end
            i += 1
        dur += now_end - now_start
        done[k] = dur
    return done






# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    S = [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("alice", 20, 30),
        ("carol", 8, 9),
    ]

    assert time_span(S) == (0, 30)
    assert time_span([]) == (None, None)

    assert sorted_sessions(S) == [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("carol", 8, 9),
        ("alice", 20, 30),
    ]
    assert sorted_sessions([]) == []

    assert max_concurrent(S) == 3
    assert max_concurrent([]) == 0

    assert contained_users(S) == {"carol"}
    assert contained_users([("a", 0, 5), ("b", 0, 5)]) == set()

    assert merged_duration_by_user(S) == {"alice": 20, "bob": 10, "carol": 1}
    assert merged_duration_by_user([("a", 0, 10), ("a", 5, 15)]) == {"a": 15}
    assert merged_duration_by_user([]) == {}

    print("p8_task10 (advanced): все assert-тесты пройдены.")
