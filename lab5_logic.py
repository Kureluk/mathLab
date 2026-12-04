"""Логіка лабораторної роботи 5: розфарбування графа у 3 кольори.

Задача розв'язується пошуком з поверненням (backtracking). Кожна спроба
присвоїти вершині певний колір утворює вузол дерева пошуку:

* корінь — початковий стан, коли жодна вершина ще не розфарбована;
* нащадки вузла — спроби розфарбувати наступну вершину в один із трьох
  кольорів;
* листок-розв'язок — повне допустиме розфарбування всіх вершин.

Якщо колір суперечить уже розфарбованим сусідам, гілка відсікається
(конфлікт). Якщо жоден колір не підходить, алгоритм повертається до
попередньої вершини — саме це і є пошук з поверненням.
"""

from dataclasses import dataclass, field


# Кольори вершин: червоний, синій, зелений.
COLORS = ("#e74c3c", "#3498db", "#2ecc71")
COLOR_NAMES = ("червоний", "синій", "зелений")

# Ребра графа Петерсена — зручний приклад для демонстрації розфарбування.
PETERSEN_EDGES = (
    (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
    (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
)


class SearchNode:
    """Вузол дерева пошуку — одна спроба розфарбувати вершину."""

    __slots__ = ("vertex", "color", "parent", "children", "status")

    def __init__(self, vertex=-1, color=-1, parent=None):
        """Створює вузол для вершини vertex і кольору color."""
        self.vertex = vertex
        self.color = color
        self.parent = parent
        self.children = []
        self.status = "open"  # open, conflict, dead, solution, root

    def path_to_root(self):
        """Повертає шлях від кореня дерева до цього вузла."""
        path = []
        node = self
        while node is not None:
            path.append(node)
            node = node.parent
        path.reverse()
        return path


@dataclass
class ColoringResult:
    """Результат розфарбування та статистика дерева пошуку."""

    colors: list | None
    root: SearchNode | None
    solution: SearchNode | None = None
    node_count: int = 0
    conflict_count: int = 0
    backtrack_count: int = 0
    vertex_count: int = 0
    edge_count: int = 0
    color_count: int = 3
    color_groups: list = field(default_factory=list)


def is_safe(graph, vertex, color, assignment):
    """Перевіряє, чи можна розфарбувати вершину в заданий колір."""
    for neighbor in range(graph.n):
        if graph.has_edge(vertex, neighbor) and assignment[neighbor] == color:
            return False
    return True


def color_graph(graph, color_count=3):
    """Розфарбовує граф у color_count кольорів за допомогою дерева пошуку."""
    n = graph.n
    result = ColoringResult(
        colors=None,
        root=None,
        vertex_count=n,
        edge_count=len(graph.edges()),
        color_count=color_count,
    )

    if n == 0:
        result.colors = []
        result.color_groups = [[] for _ in range(color_count)]
        return result

    root = SearchNode()
    root.status = "root"
    result.root = root
    result.node_count = 1

    assignment = [-1] * n

    def search(vertex, parent):
        """Рекурсивно будує дерево пошуку, починаючи з вершини vertex."""
        if vertex == n:
            return True

        for color in range(color_count):
            node = SearchNode(vertex, color, parent)
            parent.children.append(node)
            result.node_count += 1

            if not is_safe(graph, vertex, color, assignment):
                node.status = "conflict"
                result.conflict_count += 1
                continue

            assignment[vertex] = color

            if search(vertex + 1, node):
                node.status = "solution"
                if vertex == n - 1:
                    result.solution = node
                return True

            assignment[vertex] = -1
            node.status = "dead"
            result.backtrack_count += 1

        return False

    if search(0, root):
        result.colors = assignment[:]
        result.color_groups = [
            [vertex for vertex, color in enumerate(result.colors) if color == index]
            for index in range(color_count)
        ]

    return result


def is_valid_coloring(graph, colors):
    """Перевіряє, що суміжні вершини мають різні кольори."""
    if colors is None or len(colors) != graph.n:
        return False

    for vertex in range(graph.n):
        for neighbor in range(vertex + 1, graph.n):
            if graph.has_edge(vertex, neighbor) and colors[vertex] == colors[neighbor]:
                return False

    return True
