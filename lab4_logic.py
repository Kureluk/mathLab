import math


class Graph:
    """Неорієнтований зважений граф на матриці суміжності."""

    def __init__(self, n):
        """Створює граф із n вершинами без ребер."""
        self.n = n
        self.matrix = [[0] * n for _ in range(n)]

    def add_edge(self, u, v, weight=1):
        """Додає ребро між u та v із заданою вагою."""
        self.matrix[u][v] = weight
        self.matrix[v][u] = weight

    def remove_edge(self, u, v):
        """Видаляє ребро між u та v."""
        self.matrix[u][v] = 0
        self.matrix[v][u] = 0

    def has_edge(self, u, v):
        """Перевіряє, чи існує ребро між u та v."""
        return self.matrix[u][v] != 0

    def degree(self, v):
        """Повертає степінь вершини v."""
        count = 0
        for u in range(self.n):
            if self.matrix[v][u] != 0:
                count += 1
        return count

    def edges(self):
        """Повертає список ребер у вигляді (u, v, вага)."""
        result = []
        for i in range(self.n):
            for j in range(i + 1, self.n):
                if self.matrix[i][j] != 0:
                    result.append((i, j, self.matrix[i][j]))
        return result

    def copy(self):
        """Повертає незалежну копію графа."""
        result = Graph(self.n)
        for i in range(self.n):
            for j in range(self.n):
                result.matrix[i][j] = self.matrix[i][j]
        return result


def format_number(value):
    """Форматує число без зайвих нулів після коми."""
    if value == int(value):
        return str(int(value))
    return str(value)


def graph_from_adjacency(matrix):
    """Будує граф із матриці суміжності та перевіряє її."""
    n = len(matrix)
    graph = Graph(n)

    for i in range(n):
        if len(matrix[i]) != n:
            raise ValueError("Матриця суміжності повинна бути квадратною")
        for j in range(n):
            if matrix[i][j] < 0:
                raise ValueError("Вага ребра не може бути від'ємною")
            if i == j and matrix[i][j] != 0:
                raise ValueError("Петлі не підтримуються")
            if matrix[i][j] != matrix[j][i]:
                raise ValueError("Матриця суміжності повинна бути симетричною")
            graph.matrix[i][j] = matrix[i][j]

    return graph


def graph_from_incidence(matrix):
    """Будує граф із матриці інцидентності та перевіряє її."""
    n = len(matrix)
    if n == 0:
        return Graph(0)

    m = len(matrix[0])
    for row in matrix:
        if len(row) != m:
            raise ValueError("Рядки матриці інцидентності повинні бути однакової довжини")

    graph = Graph(n)

    for col in range(m):
        ends = []
        for row in range(n):
            value = matrix[row][col]
            if value < 0:
                raise ValueError("Вага ребра не може бути від'ємною")
            if value != 0:
                ends.append((row, value))

        if len(ends) == 0:
            continue
        if len(ends) != 2:
            raise ValueError(f"Ребро e{col + 1} повинно з'єднувати рівно дві вершини")

        (u, w1), (v, w2) = ends
        if w1 != w2:
            raise ValueError(f"Вага ребра e{col + 1} повинна бути однаковою з обох кінців")
        if graph.has_edge(u, v):
            raise ValueError(f"Ребро між {u + 1} і {v + 1} повторюється")

        graph.add_edge(u, v, w1)

    return graph


def _weight(graph, i, j):
    """Повертає вагу ребра або 0, якщо вершини немає в графі."""
    if i < graph.n and j < graph.n:
        return graph.matrix[i][j]
    return 0


def union(g1, g2):
    """Об'єднує графи; для спільних ребер береться більша вага."""
    n = max(g1.n, g2.n)
    result = Graph(n)

    for i in range(n):
        for j in range(i + 1, n):
            w1 = _weight(g1, i, j)
            w2 = _weight(g2, i, j)
            if w1 != 0 or w2 != 0:
                result.add_edge(i, j, max(w1, w2))

    return result


def intersection(g1, g2):
    """Залишає спільні ребра; для них береться менша вага."""
    n = max(g1.n, g2.n)
    result = Graph(n)

    for i in range(n):
        for j in range(i + 1, n):
            w1 = _weight(g1, i, j)
            w2 = _weight(g2, i, j)
            if w1 != 0 and w2 != 0:
                result.add_edge(i, j, min(w1, w2))

    return result


def difference(g1, g2):
    """Повертає ребра G1, яких немає в G2."""
    n = max(g1.n, g2.n)
    result = Graph(n)

    for i in range(n):
        for j in range(i + 1, n):
            w1 = _weight(g1, i, j)
            w2 = _weight(g2, i, j)
            if w1 != 0 and w2 == 0:
                result.add_edge(i, j, w1)

    return result


def complement(graph):
    """Будує доповнення: додає всі ребра, яких немає у графі."""
    result = Graph(graph.n)

    for i in range(graph.n):
        for j in range(i + 1, graph.n):
            if not graph.has_edge(i, j):
                result.add_edge(i, j, 1)

    return result


def is_isomorphic(g1, g2):
    """Перевіряє ізоморфізм за структурою, без урахування ваг."""
    if g1.n != g2.n:
        return False

    n = g1.n
    degree1 = [g1.degree(i) for i in range(n)]
    degree2 = [g2.degree(i) for i in range(n)]

    if sorted(degree1) != sorted(degree2):
        return False

    # Перебираємо, якій вершині G1 відповідає вершина G2,
    # і перевіряємо ребра з уже зіставленими вершинами.
    mapping = [-1] * n
    used = [False] * n

    def match(v):
        """Рекурсивно зіставляє вершину v графа G1 із вершиною G2."""
        if v == n:
            return True

        for u in range(n):
            if used[u] or degree1[v] != degree2[u]:
                continue

            ok = True
            for other in range(v):
                if (g1.matrix[v][other] != 0) != (g2.matrix[u][mapping[other]] != 0):
                    ok = False
                    break

            if ok:
                mapping[v] = u
                used[u] = True
                if match(v + 1):
                    return True
                used[u] = False
                mapping[v] = -1

        return False

    return match(0)


def is_connected(graph, vertices):
    """Перевіряє, чи всі задані вершини утворюють зв'язну частину."""
    if len(vertices) == 0:
        return True

    visited = set()
    stack = [vertices[0]]

    while stack:
        v = stack.pop()
        if v in visited:
            continue
        visited.add(v)
        for u in vertices:
            if graph.matrix[v][u] != 0:
                stack.append(u)

    return len(visited) == len(vertices)


def is_bridge(graph, u, v):
    """Перевіряє, чи є ребро між u та v мостом."""
    weight = graph.matrix[u][v]
    graph.remove_edge(u, v)

    visited = set()
    stack = [u]

    while stack:
        x = stack.pop()
        if x in visited:
            continue
        visited.add(x)
        for y in range(graph.n):
            if graph.matrix[x][y] != 0:
                stack.append(y)

    graph.add_edge(u, v, weight)
    return v not in visited


def fleury(graph, start=None):
    """Будує ейлерів шлях алгоритмом Фльорі."""
    active = []
    for v in range(graph.n):
        if graph.degree(v) > 0:
            active.append(v)

    if len(active) == 0:
        raise ValueError("Граф не має ребер")
    if not is_connected(graph, active):
        raise ValueError("Граф незв'язний — ейлерового шляху не існує")

    odd = []
    for v in active:
        if graph.degree(v) % 2 == 1:
            odd.append(v)

    if len(odd) not in (0, 2):
        raise ValueError("Ейлерового шляху не існує: непарних вершин має бути 0 або 2")

    if start is None:
        if len(odd) == 2:
            start = odd[0]
        else:
            start = active[0]
    elif start not in active:
        raise ValueError("Стартова вершина ізольована")
    elif len(odd) == 2 and start not in odd:
        raise ValueError("Почати шлях треба з непарної вершини")

    work = graph.copy()
    path = [start]
    current = start

    while True:
        neighbors = []
        for v in range(work.n):
            if work.matrix[current][v] != 0:
                neighbors.append(v)

        if len(neighbors) == 0:
            break

        # На кожному кроці беремо не міст, якщо це можливо.
        chosen = None
        for v in neighbors:
            if not is_bridge(work, current, v):
                chosen = v
                break

        if chosen is None:
            chosen = neighbors[0]

        work.remove_edge(current, chosen)
        current = chosen
        path.append(current)

    return path


def dijkstra(graph, start):
    """Знаходить найкоротші відстані від start до всіх вершин."""
    distances = [math.inf] * graph.n
    previous = [None] * graph.n
    visited = [False] * graph.n
    distances[start] = 0

    for _ in range(graph.n):
        current = None
        for v in range(graph.n):
            if not visited[v] and (current is None or distances[v] < distances[current]):
                current = v

        if current is None or distances[current] == math.inf:
            break

        visited[current] = True

        for v in range(graph.n):
            weight = graph.matrix[current][v]
            if weight != 0 and distances[current] + weight < distances[v]:
                distances[v] = distances[current] + weight
                previous[v] = current

    return distances, previous


def shortest_path(graph, start, end):
    """Повертає найкоротший шлях між start та end і його довжину."""
    distances, previous = dijkstra(graph, start)

    if distances[end] == math.inf:
        raise ValueError("Вершина недосяжна")

    path = []
    current = end
    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path, distances[end]
