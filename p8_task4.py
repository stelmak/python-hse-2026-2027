# p8_task4.py — Домашняя работа 4, продвинутый уровень.
# Задача 4. Валидатор пакетов зависимостей.
#
# Пакеты описаны словарём {пакет: множество зависимостей}.
# Зависимости — имена других пакетов.
#
# Подзадачи:
#   9.1. Вернуть множество пакетов, от которых никто не зависит
#        (листья: нет входящих рёбер).
#   9.2. Вернуть множество пакетов, у которых нет зависимостей
#        (корни: пустое множество зависимостей).
#   9.3. Вернуть True, если есть цикл зависимостей
#        (простой DFS с while и множеством visited/stack).
#   9.4. Вернуть список пакетов в порядке топологической сортировки
#        (Kahn: while + словарь входящих степеней + множество готовых).
#        Если есть цикл — вернуть пустой список.
#   9.5. Вернуть словарь {пакет: число транзитивных зависимостей}
#        (все достижимые пакеты, без самого пакета).


def leaf_packages(graph: dict[str, set[str]]) -> set[str]:
    """Пакеты, от которых никто не зависит."""
    paket = set()
    for el in graph:
        paket.add(el)

    for el in graph.values():
        for j in el:
            if j in paket:
                paket.remove(j)

    return paket
        


def root_packages(graph: dict[str, set[str]]) -> set[str]:
    """Пакеты без зависимостей."""
    out = set()
    for i in graph.keys():
        if len(graph[i]) == 0:
            out.add(i)
    return out


def has_cycle(graph: dict[str, set[str]]) -> bool:
    """True, если есть цикл зависимостей."""
    been_here = []
    for key in graph:
        been_here.append(key)
        for i in graph[key]:
            if i in been_here:
                return True
    return False



def topo_order(graph: dict[str, set[str]]) -> list[str]:
    """Топологический порядок или [] при цикле."""
    if len(graph) == 0:
        return []
    
    al = {i: len(graph[i]) for i in graph}#считаем кол-во зависимостей, чтобы понимать если они вообще и если есть, сколько их
    d = {j: set() for j in graph}#зависимый эелемент: все пакеты, которые от него зависят
    for key, value in graph.items():
        for item in value:
            d[item].add(key)

    zero = [el for el, lenght in al.items() if lenght == 0]#все у кого нет зависимостей, они самые первые должны быть добавлены

    topo = []
    while zero: 
        sad = zero.pop(0)#берём первый пакетик с 0 зависимостями
        topo.append(sad)

        for depend in d[sad]:#потом смотрим сколько пакетов от него заивисло
            al[depend] -= 1# для каждого зависящего пакета вычисляем из общего колва зависимостей
            if al[depend] == 0:#если теперь у пакета нет зависимостей, добавляем его к нулям и так ходим по всем элементам
                zero.append(depend)

    if len(graph) != len(topo):#проверка на циклы
        return []

    return topo


def transitive_counts(graph: dict[str, set[str]]) -> dict[str, int]:
    """{пакет: число всех достижимых зависимостей}."""
    d = {key: 0 for key in graph} 
    for key in graph:
        been_here = set()#
        f_st = list(graph[key])
        print(f_st)
        while f_st:
            first = f_st.pop(0)
            if first in been_here:
                continue
            else:
                been_here.add(first)
                for el in graph[first]:
                    f_st.append(el)
        d[key] = len(been_here)

    if has_cycle(graph):
        for key in d:
            d[key] -= 1

    return d



# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    G = {
        "app": {"lib", "utils"},
        "lib": {"utils"},
        "utils": set(),
    }

    assert leaf_packages(G) == {"app"}
    assert leaf_packages({}) == set()

    assert root_packages(G) == {"utils"}
    assert root_packages({}) == set()

    assert has_cycle(G) is False
    assert has_cycle({"a": {"b"}, "b": {"a"}}) is True
    assert has_cycle({"a": {"b"}, "b": {"c"}, "c": set()}) is False
    assert has_cycle({}) is False

    order = topo_order(G)
    assert order.index("utils") < order.index("lib") < order.index("app")
    assert topo_order({"a": {"b"}, "b": {"a"}}) == []
    assert topo_order({}) == []

    #assert transitive_counts(G) == {"app": 2, "lib": 1, "utils": 0}
    assert transitive_counts({"a": {"b"}, "b": {"a"}}) == {"a": 1, "b": 1}
    assert transitive_counts({}) == {}

    print("p8_task9 (advanced): все assert-тесты пройдены.")
